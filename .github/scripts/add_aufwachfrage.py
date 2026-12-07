#!/usr/bin/env python3
"""Fügt eine neue Aufwachfrage als Zeile in die Tabelle der README.md ein.

Aufruf: add_aufwachfrage.py README.md
Eingaben über Umgebungsvariablen:
  AWF_TEXT  vollständiger Posttext (Pflicht)
  AWF_URL   Link zum LinkedIn-Post (Pflicht)
  AWF_DATE  Datum TT.MM.JJJJ (optional, Standard: heute in Europe/Berlin)
"""
import datetime
import os
import re
import sys
import urllib.parse
import zoneinfo

HEADER = "|Datum|Aufwachfrage|Thread on X/LinkedIn|"
ROW_RE = re.compile(r"^\|(\d\d)\.(\d\d)\.(\d{4})\|")
INVISIBLE_RE = re.compile("[\u00ad\u034f\u200b-\u200f\u2060\ufeff\ufffc]")


def fail(msg):
    print(f"::error::{msg}")
    sys.exit(1)


def clean_text(text):
    text = INVISIBLE_RE.sub("", text.replace("\r\n", "\n").replace("\r", "\n"))
    lines = [line.strip() for line in text.split("\n")]
    # LinkedIn-Anhängsel wie "… more" / "…mehr" am Ende entfernen
    while lines and (lines[-1] == "" or re.fullmatch(r"…\s*(more|mehr)", lines[-1])):
        lines.pop()
    while lines and lines[0] == "":
        lines.pop(0)
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    if not text:
        fail("Der Text ist leer.")
    # Fehlendes Rautezeichen ergänzen, Präfix vereinheitlichen
    text = re.sub(r"^#?Aufwachfrage\s*[:;]?\s*", "#Aufwachfrage: ", text, count=1, flags=re.I)
    return text.replace("|", "\\|").replace("\n", "<br />")


def clean_url(url):
    url = url.strip()
    parsed = urllib.parse.urlsplit(url)
    host = (parsed.hostname or "").lower()
    if parsed.scheme not in ("http", "https") or not (
        host == "lnkd.in" or host == "linkedin.com" or host.endswith(".linkedin.com")
    ):
        fail(f"Kein LinkedIn-Link: {url}")
    # Tracking-Parameter (utm_source, rcm, …) entfernen
    return urllib.parse.urlunsplit(("https", parsed.netloc, parsed.path, "", ""))


def parse_date(value):
    if not value.strip():
        return datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Berlin")).date()
    try:
        return datetime.datetime.strptime(value.strip(), "%d.%m.%Y").date()
    except ValueError:
        fail(f"Ungültiges Datum (erwartet TT.MM.JJJJ): {value}")


def main():
    readme = sys.argv[1]
    text = clean_text(os.environ.get("AWF_TEXT", ""))
    url = clean_url(os.environ.get("AWF_URL", ""))
    date = parse_date(os.environ.get("AWF_DATE", ""))

    with open(readme, encoding="utf-8") as f:
        lines = f.read().split("\n")

    if any(url in line for line in lines if ROW_RE.match(line)):
        print(f"::notice::Dieser Post ist schon im Archiv: {url}")
        return

    try:
        start = lines.index(HEADER) + 2
    except ValueError:
        fail("Tabellenkopf in der README nicht gefunden.")

    row = f"|{date:%d.%m.%Y}|{text}|[LinkedIn]({url})|"
    pos = start
    while pos < len(lines):
        m = ROW_RE.match(lines[pos])
        if not m:
            break
        existing = datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        if existing <= date:
            break
        pos += 1
    lines.insert(pos, row)

    with open(readme, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Eingefügt in Zeile {pos + 1}: {row}")
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"date={date:%d.%m.%Y}\nchanged=true\n")


if __name__ == "__main__":
    main()
