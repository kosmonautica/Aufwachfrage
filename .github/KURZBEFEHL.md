# Aufwachfrage per Kurzbefehl archivieren

Der Workflow [`add-aufwachfrage.yml`](workflows/add-aufwachfrage.yml) fügt eine neue Aufwachfrage
oben in die Tabelle der README ein und committet direkt auf `main`. Gestartet wird er per
Apple-Kurzbefehl (iPhone und Mac) oder von Hand unter **Actions → Aufwachfrage archivieren → Run workflow**.

Was der Workflow automatisch macht:

- Datum = heute (Europe/Berlin), falls keins angegeben ist
- Zeilenumbrüche → `<br />`, `|` wird maskiert, doppelte Leerzeichen und unsichtbare Zeichen entfernt
- fehlendes `#` vor `Aufwachfrage:` wird ergänzt, ein angehängtes „… more“ entfernt
- Tracking-Parameter (`?utm_source=…`) werden aus dem Link entfernt
- ist der Link schon im Archiv, passiert nichts (kein Duplikat)

## 1. GitHub-Token anlegen (einmalig)

1. github.com → Profilbild → **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**
2. Name: `Aufwachfrage-Kurzbefehl`, Ablaufdatum nach Wunsch (z. B. 1 Jahr)
3. **Repository access:** *Only select repositories* → `kosmonautica/Aufwachfrage`
4. **Permissions → Repository permissions → Actions:** *Read and write* (sonst nichts)
5. Token erzeugen und kopieren (er wird nur einmal angezeigt)

Der Token steckt später im Kurzbefehl. Den Kurzbefehl deshalb nicht mit anderen teilen.

## 2. Kurzbefehl bauen (einmalig, Kurzbefehle-App)

Neuer Kurzbefehl, Name **Aufwachfrage archivieren**. Aktionen in dieser Reihenfolge:

1. **Zwischenablage abrufen**
2. **Nach Eingabe fragen** – Frage: `Text der Aufwachfrage`, Eingabetyp *Text*,
   Standardantwort: *Zwischenablage*, *Mehrzeilig* an.
   Danach **Variable festlegen** → `Text`
3. **URLs abrufen aus** *Kurzbefehl-Eingabe*
4. **Wenn** *URLs* **hat keinen Wert**
   - **Nach Eingabe fragen** – Frage: `Link zum Post`, Eingabetyp *URL* → **Variable festlegen** → `Link`
   - **Sonst**
   - **Variable festlegen** → `Link` = *URLs*
   - **Ende Wenn**
5. **Inhalte von URL abrufen**
   - URL: `https://api.github.com/repos/kosmonautica/Aufwachfrage/actions/workflows/add-aufwachfrage.yml/dispatches`
   - Methode: **POST**
   - Header:
     - `Authorization` = `Bearer DEIN_TOKEN`
     - `Accept` = `application/vnd.github+json`
   - Anfragetext: **JSON**
     - `ref` (Text) = `main`
     - `inputs` (Wörterbuch):
       - `text` (Text) = Variable *Text*
       - `url` (Text) = Variable *Link*
6. **Wenn** *Inhalte von URL* **hat einen Wert**
   - **Ergebnis anzeigen** *Inhalte von URL* (das ist dann eine Fehlermeldung von GitHub)
   - **Sonst**
   - **Mitteilung anzeigen** `Aufwachfrage archiviert ✓`
   - **Ende Wenn**

Einstellungen des Kurzbefehls (ⓘ):

- **Im Share-Sheet anzeigen** an, Eingabetypen: *URLs* und *Text*
- Auf dem Mac zusätzlich: **In Menüleiste anheften** und/oder eine Tastenkombination vergeben

Über iCloud ist der Kurzbefehl danach auf iPhone und Mac verfügbar.

## 3. Täglicher Ablauf

**iPhone (LinkedIn-App)**

1. Aufwachfrage schreiben, Text markieren und **kopieren**, dann posten
2. Am fertigen Post **Teilen** → im iOS-Teilen-Menü **Aufwachfrage archivieren**
3. Text prüfen (ist vorausgefüllt) → **Fertig** → Meldung „archiviert ✓“

**Mac**

1. Text kopieren, posten
2. Kurzbefehl starten (Menüleiste/Tastenkombination), Text prüfen → **Fertig**
3. Bei LinkedIn am Post „…“ → **Link zum Beitrag kopieren**, im Kurzbefehl einfügen → **Fertig**

Nach ca. einer Minute steht die Frage in der README. Ob es geklappt hat, zeigt der Tab **Actions** im Repository.
