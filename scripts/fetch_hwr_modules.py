import re
from collections import defaultdict
from html import unescape
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urljoin

from requests import Session
from requests.exceptions import ConnectionError, Timeout


CATALOG_URL = "https://sam.hwr-berlin.de/de/vorlesungsverzeichnis"
FILTER_URL = CATALOG_URL + "?intent=filter&only-my-courses=0&year=2026&term=1&search-text=&studyProgramId="
OUTPUT = Path(__file__).resolve().parents[1] / "hwr_modules.sql"
PAGE_RANGE = re.compile(r'class="simo-pagination-count">\s*<b>(\d+) - (\d+)</b> von <b>(\d+)</b>')
COURSE_TABLE = re.compile(r'<table class="table table-bordered table-update"[^>]*>.*?<tbody>(.*?)</tbody>', re.DOTALL)
SELECTED = re.compile(r'<option value="([^"]*)"[^>]*\bselected\b')


def fetch_module_names(get_html):
    index = get_html(FILTER_URL)
    program_options = select_options(index, "studyProgramId")
    programs = re.sub(r'<optgroup label="ZT_Dummy">.*?(?=<optgroup|$)', "", program_options, flags=re.DOTALL)
    program_ids = list(dict.fromkeys(re.findall(r'<option value="(\d+)"', programs)))
    if not program_ids:
        raise ValueError("S.A.M. liefert keine Studiengangsfilter.")
    print(f"S.A.M.: prüfe die Gesamtansicht und {len(program_ids)} Studiengangsfilter.", flush=True)

    # S.A.M. merkt sich die Seitengröße und die Filter in derselben Sitzung.
    page_size_link = re.search(r'href="(\?paginationSize=200&[^"]+)"', index)
    if page_size_link:
        index = get_html(urljoin(CATALOG_URL, unescape(page_size_link[1])))

    offers = defaultdict(set)
    collect_offers(get_html, index, "", offers)
    for program_id in program_ids:
        collect_offers(get_html, get_html(FILTER_URL + program_id), program_id, offers)

    if not offers:
        raise ValueError("S.A.M. hat keine Lehrangebote für das Wintersemester 2026/27 geliefert.")
    print(f"S.A.M.: {len(offers)} unterschiedliche Angebotsnummern.", flush=True)
    names = {offer_name(labels) for labels in offers.values()}
    return sorted(names, key=lambda name: (name.casefold(), name))


def select_options(source, name):
    select = re.search(rf'<select\b[^>]*name="{name}"[^>]*>(.*?)</select>', source, re.DOTALL)
    if not select:
        raise ValueError(f"S.A.M. liefert keinen Filter für {name}.")
    return select[1]


def collect_offers(get_html, index, program_id, offers):
    result = PAGE_RANGE.search(index)
    if not result:
        read_offers(index, program_id, None, offers)
        return

    _, size, total = map(int, result.groups())
    if not 0 < size <= total:
        raise ValueError(f"Ungültige S.A.M.-Trefferzahl für {program_id or 'die Gesamtansicht'}.")
    read_offers(index, program_id, (1, size, total), offers)
    if size == total:
        return

    page_link = re.search(r'href="\?page=2(&[^"]+)"', index)
    if not page_link:
        raise ValueError(f"Folgeseiten fehlen für {program_id or 'die Gesamtansicht'}.")
    query = unescape(page_link[1])
    for page, offset in enumerate(range(size, total, size), start=2):
        source = get_html(f"{CATALOG_URL}?page={page}{query}")
        read_offers(source, program_id, (offset + 1, min(offset + size, total), total), offers)


def read_offers(source, program_id, expected_range, offers):
    scope = program_id or "Gesamtansicht"
    for name, value in (("year", "2026"), ("term", "1"), ("studyProgramId", program_id)):
        selected = SELECTED.search(select_options(source, name))
        if (selected[1] if selected else "") != value:
            raise ValueError(f"S.A.M.-Filter {name} stimmt nicht für {scope}.")

    body = COURSE_TABLE.search(source)
    if not body:
        raise ValueError(f"S.A.M.-Tabelle fehlt für {scope}.")
    rows = re.findall(r"<tr>(.*?)</tr>", body[1], re.DOTALL)
    if expected_range is None:
        if rows or not re.search(r'<div class="simo-pagination">\s*</div>', source):
            raise ValueError(f"S.A.M.-Ergebnis für {scope} ist unvollständig.")
        return

    result = PAGE_RANGE.search(source)
    first, last, _ = expected_range
    if not result or tuple(map(int, result.groups())) != expected_range or len(rows) != last - first + 1:
        raise ValueError(f"S.A.M.-Seite für {scope} ist unvollständig (erwartet {first}–{last}).")
    for row in rows:
        columns = dict(re.findall(r'<td data-column="(offer-number|series-label)"[^>]*>(.*?)</td>', row, re.DOTALL))
        if len(columns) != 2:
            raise ValueError(f"Erwartete Spalten fehlen im S.A.M.-Ergebnis für {scope}.")
        code, name = (cell_text(columns[column]) for column in ("offer-number", "series-label"))
        if not code or not name or "\0" in name:
            raise ValueError(f"Ungültiges Lehrangebot im S.A.M.-Ergebnis für {scope}.")
        offers[code].add(name)


def cell_text(markup):
    return " ".join(unescape(re.sub(r"<[^>]+>", "", markup)).split())


def offer_name(labels):
    if len(labels) > 1:
        # S.A.M. hängt Gruppennamen mit " - " an die Bezeichnung des Lehrangebots an.
        prefixes = {label.partition(" - ")[0] for label in labels}
        if len(prefixes) == 1:
            return prefixes.pop()
    label = min(labels, key=lambda label: (len(label), label))
    title, _, group = label.partition(" - ")
    if group == title or re.fullmatch(r" (?:Blended|Abend|(?:Bl|Pr|dual) \d+)", group.removeprefix(title)):
        return title
    return label


def render_sql(names):
    values = ",\n".join("    ('" + name.replace("'", "''") + "')" for name in names)
    return f"""-- HWR Berlin: öffentliche S.A.M.-Lehrangebote im Wintersemester 2026/27.
-- Gesamtansicht und einzelne Studiengangsfilter zusammengeführt.
-- Reproduzierbar mit python3 scripts/fetch_hwr_modules.py

INSERT INTO module (name) VALUES
{values};
"""


def main():
    try:
        with Session() as session, TemporaryDirectory(dir=OUTPUT.parent) as temp_dir:
            names = fetch_module_names(lambda url: download_page(session, url))
            generated_file = Path(temp_dir) / OUTPUT.name
            generated_file.write_text(render_sql(names), encoding="utf-8")
            generated_file.replace(OUTPUT)
    except (OSError, ValueError) as error:
        raise SystemExit(f"SQL-Erzeugung fehlgeschlagen: {error}") from error

    print(f"{OUTPUT.name}: {len(names)} eindeutige Lehrangebotsnamen")


def download_page(session, url):
    for attempt in range(3):
        try:
            response = session.get(url, timeout=(10, 30))
            response.raise_for_status()
            return response.content.decode("utf-8")
        except (ConnectionError, Timeout) as error:
            if attempt == 2:
                raise ValueError(f"Abruf nach drei Versuchen fehlgeschlagen ({url}): {error}") from error


if __name__ == "__main__":
    main()
