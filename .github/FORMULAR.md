# Aufwachfrage per Formular archivieren

Der einfachste Weg vom iPhone (oder Mac): ein GitHub-Formular ausfüllen.
Die Action [`aufwachfrage-issue.yml`](workflows/aufwachfrage-issue.yml) trägt die Frage
in die README ein, kommentiert „Archiviert ✓“ und schließt das Issue.

**Formular-Link:** https://github.com/kosmonautica/Aufwachfrage/issues/new?template=aufwachfrage.yml

## Einmalig einrichten (iPhone)

1. Den Formular-Link in Safari öffnen und bei GitHub angemeldet sein.
2. **Teilen** → **Zum Home-Bildschirm** → Name z. B. „Aufwachfrage“ → **Hinzufügen**.

## Täglicher Ablauf

1. Aufwachfrage auf LinkedIn posten.
2. Text des Posts kopieren und im Formular ins Feld **Text** einfügen.
3. In LinkedIn am Post **Teilen** → **Link kopieren**, ins Feld **Link** einfügen.
4. **Create** / **Submit** tippen.

Nach ca. einer Minute steht die Frage in der README und das Issue ist geschlossen.
Bei einem Fehler bleibt das Issue offen und ein Kommentar sagt, was nicht stimmte.

## Hinweise

- Verarbeitet werden nur Formulare, die der Repository-Besitzer selbst anlegt.
- Datum leer lassen = heute (deutsche Zeit). Für Nachträge das Datum als TT.MM.JJJJ eintragen.
- Ist der Link schon im Archiv, wird nichts geändert (kein Duplikat).
- Gleiche Bereinigung wie beim Kurzbefehl: Zeilenumbrüche → `<br />`, fehlendes `#` ergänzt, Tracking-Parameter entfernt.
