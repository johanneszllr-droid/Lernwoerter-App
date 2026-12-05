# Lernwörter-App – To-do

Stand: 05.12.2026 · Geprüft gegen `dev` Commit `aae367c`.
Ablage: Repo, Branch `dev`, `docs/07-TODO.md`. **Diese Fassung ist maßgeblich** (Kopie im Claude-Projekt unter `konzept/07-TODO.md`). Das Repo ist öffentlich.

**Diese Datei enthält nur, was umgesetzt werden soll.** Diskussionen und offene Fragen gehören nach `06-ENTSCHEIDUNGEN.md` (V-xx, O-xx), reine Informationen in die Fachdokumente `01`–`04`. Erst wenn eine Idee entschieden ist, kommt sie hierher.

---

## Regeln

1. **Jede Aufgabe bekommt eine feste Nummer `T-xxx`.** Nummern werden nie neu vergeben.
2. **Neue Aufgaben** kommen ans Ende der Übersicht und als Eintrag nach der Vorlage unten.
3. **Der Status steht nur in der Übersicht.** Ändert sich der Status, wird nur diese Zeile angepasst.
4. **Je Aufgabe ein eigener Commit** auf `dev`. Die Commit-Nachricht nennt die Nummer, z. B. `T-003: Nur eine Abfrage in der Erfolgsmeldung`. Im selben Commit wird der Status hier auf ✅ gesetzt und der Hash eingetragen.
5. **Ist eine Aufgabe live,** wandert sie ins Archiv am Ende.

### Status

| Status | Bedeutung | Wer handelt |
|---|---|---|
| 🆕 Neu | eingetragen, noch nicht geprüft | Joe/Claude prüfen |
| ❓ Rückfrage | Detail offen, siehe Feld „Rückfrage“ | Joe |
| ⏸️ OK fehlt | klar beschrieben, braucht nur Joes Freigabe | Joe |
| 🟢 Ready | freigegeben, kann umgesetzt werden | Claude Code |
| 🔨 In Arbeit | wird gerade umgesetzt | Claude Code |
| ✅ Auf dev | umgesetzt, Test unter `/dev` | Joe testet |
| 🚀 Live | in `main` | – |

---

## Übersicht

| Nr. | Aufgabe | Bereich | Art | Status |
|---|---|---|---|---|
| T-001 | Expeditions-Symbol als Wasserzeichen auf der Lernkarte | Entdecken | Design | ❓ Rückfrage |
| T-002 | Expeditions-Kasten über der Karte verkleinern/integrieren | Entdecken | Design | ❓ Rückfrage |
| T-003 | Nach „Expedition beenden“ nichts automatisch vorlesen | Entdecken | Logik | 🟢 Ready |
| T-004 | Erfolgsmeldung: nur eine Abfrage „Weiterlernen / Beenden“ | Entdecken | Logik | 🟢 Ready |
| T-005 | „Neu entdeckt“ als kleine Schatzkarte nach der Erfolgsmeldung | Entdecken | Logik + Design | 🟢 Ready |
| T-006 | Expeditionskarte im Hafen kompakter, Münze mit Grauschleier | Hafen | Design | ✅ Auf dev |
| T-007 | Schatztruhe innen: Münzen statt zweiter Truhe | Schatztruhe | Design | ✅ Auf dev |
| T-008 | Profilbilder und Profilauswahl groß | Profile | Design | 🟢 Ready |
| T-009 | Aktives Kind in der Statusleiste groß, Modus-Hinweis kurz | Statusleiste | Design | 🟢 Ready |
| T-010 | Fälligkeit nach Kalendertag statt Uhrzeit (BR-05) | Lernlogik | Fix | ✅ Auf dev |
| T-011 | Expeditionsdatum lokal statt UTC (BR-06) | Hafen | Fix | ⏸️ OK fehlt |
| T-012 | `/api/words` nicht auf github.io abfragen (BR-03) | Technik | Fix | ⏸️ OK fehlt |
| T-013 | Bilder als WebP verkleinern (BR-07) | Technik | Fix | ⏸️ OK fehlt |
| T-014 | Kontrast grauer Text (BR-10) | Design | Fix | ⏸️ OK fehlt |
| T-015 | Wiktionary-Satz in der README korrigieren (BR-02) | Doku | Fix | ⏸️ OK fehlt |
| T-016 | Release `dev` → `main` | Release | Release | ❓ Rückfrage |
| T-017 | Reiner Zufall unter den fälligen Wörtern | Lernlogik | Logik | ✅ Auf dev |
| T-018 | Filter „Schatztruhe“ entfernt, Intensiv mit 🎯 statt 🔥 | Entdecken | Design | ✅ Auf dev |

---

## Vorlage für neue Einträge

```
### T-xxx · Titel
- **Bereich:** Entdecken | Hafen | Schatztruhe | Profile | Statusleiste | Eltern | Lernlogik | Daten | Technik | Doku | Release
- **Art:** Logik | Design | Fix | Daten | Doku | Release
- **Quelle:** woher (Chat + Datum, BR-xx, Mockup …)
- **Bezug:** F-xx / V-xx / O-xx, falls vorhanden
- **Was:** Ist-Zustand → Soll-Zustand, kurz und eindeutig
- **Fertig, wenn:** prüfbare Abnahmekriterien
- **Rückfrage:** nur bei Status ❓
- **Commit:** Hash, sobald umgesetzt
```

---

## Einträge

### T-001 · Expeditions-Symbol als Wasserzeichen auf der Lernkarte
- **Bereich:** Entdecken · **Art:** Design
- **Quelle:** Chat 05.12.2026
- **Was:** Läuft eine Expedition, erscheint das Symbol ihrer Insel (z. B. Schneeflocke, Baum, Fußball) blass als Wasserzeichen auf der Lernkarte.
- **Fertig, wenn:** Das Symbol ist sichtbar, aber das Wort, die Eingabe und die Knöpfe bleiben voll lesbar. Ohne Expedition gibt es kein Wasserzeichen.
- **Rückfrage:** einmal zentral oder in allen vier Ecken?

### T-002 · Expeditions-Kasten verkleinern/integrieren
- **Bereich:** Entdecken · **Art:** Design
- **Quelle:** Chat 05.12.2026
- **Was:** Ist: eigenes Banner über der Karte (Insel, Ziel, Fortschritt, „Beenden“). Soll: kleiner bzw. ins Hauptfeld der Lernkarte integriert, kein eigener Bereich.
- **Fertig, wenn:** Insel, Fortschritt und „Beenden“ sind weiter erreichbar, und die Lernkarte rückt sichtbar nach oben.
- **Rückfrage:** Interpretation aus dem Diktat – stimmt das so?

### T-003 · Nach „Expedition beenden“ nichts automatisch vorlesen
- **Bereich:** Entdecken · **Art:** Logik
- **Quelle:** Chat 05.12.2026
- **Was:** Ist: Nach dem Beenden wird sofort das nächste Wort vorgelesen. Soll: Es wird nichts vorgelesen, das Kind startet selbst.
- **Fertig, wenn:** Nach „Beenden“ ist es still. Die Sprachausgabe startet erst nach einer Aktion des Kindes.

### T-004 · Erfolgsmeldung: nur eine Abfrage
- **Bereich:** Entdecken · **Art:** Logik
- **Quelle:** Chat 05.12.2026
- **Was:** Ist: „Weiterlernen“ / „Für heute fertig“, danach noch eine Abschiedsmeldung mit „Doch weiterlernen“. Soll: Die Frage kommt genau einmal.
- **Fertig, wenn:** Zwischen Erfolgsmeldung und Ende bzw. nächster Karte gibt es genau eine Entscheidung.

### T-005 · „Neu entdeckt“ als kleine Schatzkarte
- **Bereich:** Entdecken · **Art:** Logik + Design
- **Quelle:** Chat 05.12.2026
- **Bezug:** F-23 (B0 → B1 = entdeckt)
- **Was:** Ist: eine Textzeile „🗺️ Neu entdeckt: …“ in der Erfolgsmeldung. Soll: Sind Wörter neu in Box 1 gerückt, erscheint direkt nach der Erfolgsmeldung eine kleine Schatzkarte mit genau diesen Wörtern.
- **Fertig, wenn:** Gezeigt werden nur die seit der letzten Meldung neu in Box 1 gerückten Wörter. Ohne neue Wörter erscheint keine Karte. Bei vielen Wörtern ist die Darstellung kompakt.

### T-006 · Expeditionskarte im Hafen
- **Bereich:** Hafen · **Art:** Design
- **Quelle:** Chat 05.12.2026
- **Was:**
  1. Die Karte insgesamt kompakter.
  2. Das Material (Bronze, Silber, Gold …) steht in Zeile 1 direkt hinter Insel und Wortzahl.
  3. Die Münze zeigt die volle Materialfarbe mit Grauschleier. Der Schleier weicht mit dem Fortschritt schrittweise wie ein Füllbalken, bis die Münze glänzt.
- **Fertig, wenn:** Das Material ist schon vor dem Start erkennbar, 0 % ist ganz grau, 100 % glänzt ohne Schleier, und es passen mehr Karten auf den Bildschirm als heute.
- **Commit:** `1c555bd`

### T-007 · Schatztruhe innen: Münzen statt zweiter Truhe
- **Bereich:** Schatztruhe · **Art:** Design
- **Quelle:** Chat 05.12.2026
- **Was:** Die Truhe bleibt das Bild im Menü. In der Schatztruhe zeigt die Münzanzeige die gesammelten Münzen statt noch einmal eine Truhe.
- **Fertig, wenn:** Innen ist kein Truhenbild mehr in der Münzanzeige, die Münzen sind sichtbar.
- **Commit:** `81b2e02`

### T-008 · Profilbilder und Profilauswahl groß
- **Bereich:** Profile · **Art:** Design
- **Quelle:** Chat 05.12.2026
- **Was:** Die Avatare (heute ca. 26 px in der Liste, 44 px in der Bildauswahl) werden fast bildschirmfüllende Kacheln. Die Auswahl insgesamt wird größer. Bearbeiten und Löschen bleiben klein.
- **Fertig, wenn:** Auf dem Handy ist jedes Profil mit einem Daumen bequem zu treffen, und die Tasten für Bearbeiten und Löschen sind nicht versehentlich erreichbar.

### T-009 · Statusleiste: aktives Kind groß, Modus-Hinweis kurz
- **Bereich:** Statusleiste · **Art:** Design
- **Quelle:** Chat 05.12.2026
- **Was:** Der `profile-chip` (Bild und Name des aktiven Kindes) wird deutlich größer. Der Modus-Hinweis wird kürzer: „Browser-Modus“ bzw. „Server-Modus“ ohne Zusatz in Klammern.
- **Fertig, wenn:** Man erkennt sofort, welches Kind aktiv ist, und die Statusleiste bleibt einzeilig.

### T-010 · Fälligkeit nach Kalendertag (BR-05)
- **Bereich:** Lernlogik · **Art:** Fix
- **Quelle:** `BOT-REVIEW.md`
- **Was:** `LeitnerModule.isDue` und `tageBisFaellig` vergleichen lokale Kalendertage statt 24-Stunden-Blöcke.
- **Fertig, wenn:** Ein Wort, das Montag 18 Uhr in Box 2 kam, ist Mittwoch ab 0 Uhr fällig.
- **Commit:** `2121c20`

### T-011 · Expeditionsdatum lokal (BR-06)
- **Bereich:** Hafen · **Art:** Fix
- **Quelle:** `BOT-REVIEW.md`
- **Was:** `start` und `datum` der Expeditionen nutzen dieselbe lokale Datumsfunktion wie der Streak.
- **Fertig, wenn:** Auch zwischen 0 und 2 Uhr steht der richtige Tag.

### T-012 · `/api/words` nicht auf github.io (BR-03)
- **Bereich:** Technik · **Art:** Fix
- **Quelle:** `BOT-REVIEW.md`
- **Was:** Die Server-Abfrage beim Start entfällt, wenn die App auf `github.io` läuft.
- **Fertig, wenn:** Auf GitHub Pages gibt es keine Anfrage an `/api/words`. Auf dem Raspberry Pi bleibt alles unverändert.

### T-013 · Bilder verkleinern (BR-07)
- **Bereich:** Technik · **Art:** Fix
- **Quelle:** `BOT-REVIEW.md`
- **Was:** Die Momo-Bilder werden als WebP gespeichert und auf die Anzeigegröße verkleinert.
- **Fertig, wenn:** Alle Bilder zusammen sind unter 1 MB, ohne sichtbaren Qualitätsverlust.

### T-014 · Kontrast (BR-10)
- **Bereich:** Design · **Art:** Fix
- **Quelle:** `BOT-REVIEW.md`
- **Was:** Grauer Text `#86868b` wird dunkler.
- **Fertig, wenn:** Der Kontrast liegt bei mindestens 4,5 : 1.

### T-015 · README Wiktionary (BR-02)
- **Bereich:** Doku · **Art:** Fix
- **Quelle:** `BOT-REVIEW.md`
- **Was:** Der Satz „keine persönlichen Daten“ wird korrigiert: Die IP-Adresse geht an Wikimedia.
- **Fertig, wenn:** Die README beschreibt es zutreffend.

### T-016 · Release `dev` → `main`
- **Bereich:** Release · **Art:** Release
- **Quelle:** To-do-Abgleich 05.12.2026
- **Was:** Live läuft 1.4.10 ohne Profile. Alles aus dem Archiv „Auf dev“ geht live.
- **Fertig, wenn:** `main` hat den Stand von `dev`, alte Backups sind importierbar, und ein bestehender Lernstand wird korrekt nach Profil 1 migriert.
- **Rückfrage:** Wann? Welche T-Nummern müssen vorher erledigt sein (Vorschlag: T-010, T-012 und die Entscheidung zu BR-01 GoatCounter)?

### T-017 · Reiner Zufall unter den fälligen Wörtern
- **Bereich:** Lernlogik · **Art:** Logik
- **Quelle:** Chat 05.12.2026 (Claude Code)
- **Was:** Ist: Beim Entdecken (Filter „Alle“) wurden fällige Wörter nach Box gewichtet gezogen (Box 1 = 5 Lose … Box 5 = 1 Los). Soll: Jedes heute fällige Wort aus Box 1–5 hat dieselbe Chance; wann ein Wort dran ist, regeln allein die Leitner-Abstände. Gilt auch für den Intensiv-Filter.
- **Fertig, wenn:** Bei 15 Wörtern in Box 1 und 5 fälligen in Box 2 kommen Box-2-Wörter in etwa jeder vierten Karte (25 %), nicht fällige gar nicht.
- **Commit:** `6ca04d9`

### T-018 · Filter „Schatztruhe“ entfernt, Intensiv mit 🎯
- **Bereich:** Entdecken · **Art:** Design
- **Quelle:** Chat 05.12.2026 (Claude Code)
- **Was:** Ist: Filter „Alle“, „🔥 Intensiv“, „Schatztruhe“; 🔥 stand für Streak und Intensiv. Soll: Nur noch „Alle“ und „🎯 Intensiv“ (zur Vorbereitung auf einen Test); 🔥 nur noch für den Streak. Truhen-Wörter werden nicht mehr abgefragt, außer als Intensiv markiert oder zum Auffüllen einer Expedition.
- **Fertig, wenn:** Es gibt keinen Filter „Schatztruhe“, Intensiv zeigt überall 🎯 (Filter und Markierung im Wörterbuch), README angepasst.
- **Commit:** `7dc89d5`

---

## Archiv

### ✅ Auf dev, noch nicht live (03.–04.12.2026, vor Einführung der T-Nummern)

- Profile für mehrere Kinder, getrennte Sicherungen (F-01, F-02)
- Feld `tags`, Themen-Tags vergeben (F-03)
- Schwierigkeit D1–D4, D-Wert-Berechnung (F-04, F-09)
- Zwischenbilanz spätestens alle 10 Karten
- Streak mit Joker, Rekord- und Willkommen-Meldung, Streak-Bonus
- Taler in Schatztruhe und Erfolgsmeldung, Rang mit Fortschrittsbalken
- Orte Entdecken, Hafen, Schatztruhe; Eltern-Menü ☰
- Expeditionen (Münz-Challenges) mit Münzen (F-06)
- Hafen mit Schatzkarte; „Neu entdeckt“ als Textzeile
- Box 1 rückt erst nach, wenn nichts mehr dran ist (O-13); Kind nimmt keine Aufträge selbst an (F-20)
- Winterwörter für die Winter-Expedition

### 🚀 Live

– noch nichts seit Einführung dieser Datei
