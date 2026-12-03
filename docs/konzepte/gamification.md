# Konzept: Belohnungssystem & Gamification

> **Status:** Konzept / Ideensammlung – noch nicht umgesetzt, noch keine Implementierungsvorgabe.
> Entstanden in einer Konzept-Session (03.12.2026). Offene Entscheidungen sind unten markiert.
> Vor einer Umsetzung bitte mit Joe abstimmen, welche Ausbaustufe dran ist.

## Ziel

Das Kind (ca. 9 Jahre) soll regelmäßig und sorgfältig üben. Die Belohnungen sollen das **richtige Schreiben** fördern, nicht das schnelle Durchklicken.

## Grundregeln

1. **Belohnt wird Richtigkeit, nicht Menge oder Tempo.**
2. **Verdiente Ränge und Abzeichen werden nie weggenommen.**
3. **Freischaltungen hängen an Lerninhalten**, nicht an Spielzeit.
4. **Keine Mini-Spiele.** Alles verpackt das normale Wörterschreiben.
5. **Der Lernkern bleibt das Leitner-System**, das bereits existiert.
6. **Wenige, verständliche Systeme.** Ein 9-Jähriges muss die Elemente ohne Erklärung auseinanderhalten können.

## Kernmodell – vier Elemente, je ein Zeithorizont

| Element | Zeithorizont | Quelle | Belohnung |
|---|---|---|---|
| Schatztruhe | dauerhaft | gemeisterte Wörter | Rang + Abzeichen |
| Tagesziel + Streak | täglich | Karten pro Tag | Truhe öffnen |
| Tagesaufgaben | täglich | kleine gelenkte Aufgaben | (spätere Stufe) |
| Saison-Challenges | saisonal | Themen-/Mengenziele im Zeitfenster | Skins, Sonderabzeichen |

### 1. Schatztruhe (dauerhaft)

- Enthält alle **gemeisterten Wörter** als Münzen. Gemeistert heißt: im letzten Leitner-Fach.
- **Rostende Münzen:** Wird ein gemeistertes Wort später falsch geschrieben, fällt es im Leitner-System zurück.
  - Die Münze bleibt in der Truhe, wird aber als rostig dargestellt.
  - Durch Wiederholung wird sie wieder „poliert“.
  - Für **neue** Abzeichen zählen nur glänzende Münzen. Bereits verdiente Abzeichen bleiben.
  - Sanft umsetzen: keine Warnungen, kein Druck, nur ein optionaler Polier-Modus. Duolingo hatte mit einer ähnlichen Abbau-Mechanik („cracked skills“) Akzeptanzprobleme und hat sie wieder abgeschafft.
- **Gesamtrang:** eine Titelleiter nach Anzahl der Münzen. Schwellen z. B. 1, 5, 10, 100, 200, 300, 500, 1000.
- **Abzeichen in Disziplinen**, jeweils mit Material-Stufen:
  Bronze → Silber → Gold → Smaragd → Diamant → Radioaktiv ☢️
  - Disziplinen: **Nomen** (misst praktisch die Großschreibung), **Verben**, **Adjektive**, **Fremdwörter**, **Englisch**
  - Später ggf. auch Rechtschreibmerkmale (ie, Doppelkonsonant, Dehnungs-h …)
  - **Eigene Schwellen je Disziplin**, weil die Wortpools unterschiedlich groß sind. Prozentwerte vom Pool würden sich beim Hinzufügen von Wörtern verschieben.
- **Sammelalbum:** Noch fehlende Abzeichen werden als Silhouetten angezeigt.

### 2. Tagesziel + Streak (täglich)

- Ein Tagesziel existiert bereits (Settings → Tägliche Lerneinheit). Idee: Das **Kind wählt das Ziel selbst**, z. B. 10, 20 oder 30.
- **Streak** = Tage am Stück mit erreichtem Tagesziel.
- **1 Joker pro Woche** schützt den Streak bei einer Lücke, z. B. an einem Kranktag.
- **Truhe öffnen:** Ist das Tagesziel erreicht, gibt es eine kleine **Zufallsbelohnung**, z. B. einen Sticker oder einen Piratenspruch. Ohne Geld, ohne Kauf.
- Tages- und Wochenrekorde werden **nicht** umgesetzt. Sie werden irgendwann unschlagbar; das Tagesziel ersetzt sie.

### 3. Tagesaufgaben (spätere Ausbaustufe)

- 2–3 kleine, wechselnde Aufgaben pro Tag, z. B.:
  - „5 Nomen richtig“
  - „1 Comeback-Wort“ (ein Wort, das früher falsch war)
  - „3 Münzen polieren“
- Sie lenken das Üben gezielt. Sie sind kein Zusatzspiel.

### 4. Saison-Challenges (saisonal)

- **Aufbau jeder Challenge:** Bedingung → Zeitfenster → Belohnung → Fortschrittsanzeige (z. B. „7/10 🎄“).
  Eine neue Challenge ist damit nur ein neuer Dateneintrag, keine neue Logik.
- **Zählbasis:** verschiedene Wörter, beim **ersten Versuch richtig**, gesammelt über mehrere Sitzungen.
- **Belohnung: Skin**, also Icons, Töne, Effekte (z. B. Schnee) und eigene Erfolgsmeldungen. Der Skin wird **gestaffelt** freigeschaltet, z. B.:
  - 10 Wörter → Schnee
  - 20 Wörter → Icons
  - 30 Wörter → Töne und Meldungen
- **Skins sind an ein Datum gebunden** und verschwinden nach der Saison wieder.
  - Der Skin läuft länger als die Challenge, z. B. Challenge 1.–24.12., Skin bis 6.1.
- Manche Challenges geben zusätzlich ein **Sonderabzeichen**. Es wird optisch getrennt von den Leistungsabzeichen gesammelt, auf einer eigenen Sticker-Seite.
- **Jedes Jahr neu verdienen**, mit steigender Wortschwierigkeit. Am Abzeichen gibt es dafür Sterne-Stufen (Weihnachten ⭐, ⭐⭐ …).
- Der **Adventskalender** ist die Dezember-Challenge und kein eigenes System.
- **Saisons:** Winter, Weihnachten, Silvester, Frühling, Sommer, Herbst, Halloween, Karneval.
  - Bei Überschneidung gewinnt die spezifischere Saison: Silvester > Weihnachten > Winter.
  - Karneval und Ostern sind bewegliche Termine. Sie werden vom Osterdatum aus berechnet.
- **Lerneffekt sichern:** Standard-Challenges zählen *beliebige* richtige Wörter im Zeitfenster; das Thema ist nur die Verpackung. Reine Themenwort-Challenges gibt es nur als Bonus, damit die Schulwörter nicht untergehen.

## Zwei Zählbasen – bewusst getrennt

| | zählt | Horizont |
|---|---|---|
| Challenges | beim ersten Versuch richtig, verschiedene Wörter | kurzfristig |
| Schatztruhe / Abzeichen / Rang | nur gemeisterte Wörter (letztes Leitner-Fach) | langfristig |

Im UI muss das klar unterscheidbar sein. Ein Weihnachtswort kann die Challenge voranbringen, landet aber erst Wochen später in der Truhe.

## Wörter: Kategorien & Eigenschaften

- **Kategorien sind Etiketten, keine Ordner.** Ein Wort kann mehrere Etiketten haben, z. B. „Schnee“ = Winter, Wetter, Weihnachten.
  - **Saison-Kategorien:** Winter, Weihnachten, Silvester, Frühling, Sommer, Herbst, Halloween, Karneval
  - **Interessen-Kategorien:** Fußball, Eishockey, Sport, Technik, Gaming, Autos, Flugzeuge, Raumfahrt, Planeten, Wetter, Klima …
- **Fremdwörter** sind ein Rechtschreib-Merkmal, keine Themenkategorie. Ihr Fortschritt wird über eine Abzeichen-Disziplin abgebildet.
- **Englisch** ist ein eigener Modus: englische Stimme, andere Rechtschreibregeln. Englische Wörter nicht mit deutschen mischen.
- **Eigenschaften pro Wort (geplant):**
  - Kategorien (mehrere)
  - **Schwierigkeitsstufe** – wichtig, weil z. B. „Mond“ und „Schwerelosigkeit“ beide zur Raumfahrt gehören
  - Wortart
  - Rechtschreib-Merkmale (teils automatisch erkennbar)
  - Emoji
  - Sprache
- **Sitzungsmischung**, z. B. 70 % Schul- und Wiederholungswörter, 30 % Wunschkategorie.

## Feedback in der Sitzung

- **Zwischenbilanz** alle 10 Karten, kurz.
- **Endbilanz** ausführlich, mit Wiederholung der Fehlerwörter.

## Lokale Benutzer

- Mehrere Profile pro Gerät, jedes mit eigenem Fortschritt, Speicherung im Browser.
- Kein Sync zwischen Geräten. Export/Import als Backup ist deshalb wichtig.

## Brücke in die echte Welt (außerhalb der App)

Eltern können an Abzeichen echte Belohnungen knüpfen, z. B. Gold = Kinobesuch.

## Offene Entscheidungen

- [ ] Titelleiter: **Piraten** (Schiffsratte … Kapitän) **oder** Bursche → Lehrling → Meister → König → GOAT
- [ ] Saison-Skin vom Kind abwählbar oder in der Saison automatisch aktiv?
- [ ] Adventskalender: verpasste Türchen nachholbar?
- [ ] Sehen sich Profile gegenseitig (z. B. Geschwister-Vergleich)?
- [ ] Konkrete Schwellen je Abzeichen-Disziplin
- [ ] Wer pflegt die Themen-Wortlisten? (Vorschlag: KI-generierte Vorschläge je Kategorie, nach Schwierigkeit sortiert)

## Empfohlene Ausbaureihenfolge

1. Leitner (vorhanden) + **Schatztruhe** inkl. Gesamtrang
2. **Tagesziel (vom Kind gewählt) + Streak mit Joker + Truhe öffnen**
3. **Abzeichen-Disziplinen + Sammelalbum**
4. **Saison-Challenges + Skins**
5. Danach: Tagesaufgaben, rostende Münzen, lokale Profile, Englisch-Modus

## Verworfen / eingegliedert

- **Tages- und Wochenrekorde** → ersetzt durch das Tagesziel
- **Adventskalender als eigenes System** → ist die Dezember-Challenge
- **Mini-Spiele** → lenken vom Schreiben ab
