# Kokosburg: Bilder, die wir als sauberes 2D brauchen

Hier sammeln wir, bis 16 Bilder je Blatt zusammen sind. Dann entsteht jedes Blatt in einem Rutsch als Sprite-Sheet mit 4 × 4 Feldern. Gegenstände und Gegner bekommen getrennte Blätter, weil jeder Gegner mehrere Haltungen braucht.

**Warum:** Freistehende Dinge drehen sich im Spiel immer zum Spieler, Wandschmuck klebt flach an der Wand. Schräg gezeichnete Bilder wirken deshalb fehl am Platz. Gerade von vorne gezeichnet passt ein einziges Bild für alle Richtungen.

Stand: 01.01.2027, geprüft an der Kokosburg-Fassung vom 31.12.2026.

## Sprite-Sheet 1: Gegenstände

| Feld | Bild | Problem am jetzigen Bild | So soll es aussehen | Status |
|---|---|---|---|---|
| 1 | Fackel | liegt schräg | senkrecht, mit Wandhalter, Flamme gerade nach oben | gewünscht |
| 2 | Kokosnuss | eine ganze und eine halbe Nuss | eine einzelne ganze Nuss, rund (wird geworfen und dreht sich dabei) | gewünscht |
| 3 | Fass | Deckel von schräg oben sichtbar | gerade von vorne, Deckel nicht sichtbar | vielleicht |
| 4 | Rumfass | Deckel sichtbar, Hahn zeigt zur Seite | wie Fass, mit rotem Band, Hahn mittig nach vorne | vielleicht |
| 5 | Wasserfass | Blick von oben ins Wasser | wie Fass, mit blauem Band, Kelle hängt vorne | vielleicht |
| 6 | Kiste | über Eck, drei Seiten sichtbar | nur die Vorderseite, quadratisch, mit Seil und Seestern | vielleicht |
| 7 | Kokosnusshaufen | ebenfalls ganze und halbe Nuss | kleiner Stapel aus ganzen Nüssen | Vorschlag |
| 8 | Schatztruhe | über Eck, linke Seite sichtbar | Vorderseite, Schloss in der Mitte | Vorschlag |
| 9 | Kanone | schräg von der Seite | genau von der Seite, ohne Kugelhaufen | Vorschlag |
| 10 | Anker | hängt schief | senkrecht und symmetrisch | Vorschlag |
| 11 | Piratenflagge | schräge Stange, weht zur Seite | flach an der Wand hängend, ohne Stange | Vorschlag |
| 12 | Goldmünzen | von schräg oben | flacher Haufen von vorne | Vorschlag |
| 13 | Goldbeutel | Blick von oben in den Beutel | von vorne, Münzen schauen oben heraus | Vorschlag |
| 14 | Schlüssel | liegt schräg | senkrecht, Bart unten | Vorschlag |
| 15 | *frei* | | | |
| 16 | *frei* | | | |

Ideen für die freien Felder: zweites Flammenbild für die Fackel (Flackern), offene Schatztruhe.

## Sprite-Sheet 2: Gegner

Alle Gegner von vorne, mit Blick zum Spieler (nicht von oben: im Spiel sieht man sie auf Augenhöhe).

| Feld | Bild | Haltung | Status |
|---|---|---|---|
| 1 | Räuber | steht | gewünscht |
| 2 | Räuber | geht, linkes Bein vorne | gewünscht |
| 3 | Räuber | geht, rechtes Bein vorne | gewünscht |
| 4 | Räuber | holt mit dem Stinkefisch aus | gewünscht |
| 5 | Räuber | getroffen, erschrocken (fehlt bisher ganz) | gewünscht |
| 6 | Räuber | sitzt schwindlig am Boden | gewünscht |
| 7–11 | *weiterer Gegner, noch offen* | steht, geht, wirft, getroffen, sitzt | vielleicht |
| 12–16 | *weiterer Gegner, noch offen* | steht, geht, wirft, getroffen, sitzt | vielleicht |

- **Räuber:** Jetzt läuft er in allen Haltungen zur Seite, auch wenn er auf den Spieler zukommt. Ein Räuber reicht: Die Varianten mit blauem und grünem Kopftuch färben wir aus dem roten um. Kopftuch, Augenklappe, Schärpe und Beutesack sollen bleiben.
- **Hafenpirat (der Käpten):** ist ganz okay und bleibt vorerst. Er hat schon alle fünf Haltungen fast von vorne.

## Passt schon, kein neues Bild nötig

Steuerrad, Rettungsring, Wappenschild, Goldmaske, Seekarte, Globus, Laterne, Banane, Stinkefisch, Hafenbild im Fenster.

Momos Bilder sind hier noch nicht geprüft.

## Vorgaben für das Sprite-Sheet

- 4 × 4 gleich große, quadratische Felder, ein Gegenstand oder eine Figur je Feld, mittig und mit Abstand zum Rand
- genau von vorne (Kanone: genau von der Seite), ohne Perspektive und ohne sichtbare Ober- oder Seitenflächen
- gemalter Comic-Stil mit dunkler Umrisslinie, wie die jetzigen Bilder
- gleichmäßiges Licht, kein Schatten auf dem Boden und kein Lichtschein um die Fackel: beides macht das Spiel selbst
- durchsichtiger Hintergrund, sonst einfarbig Magenta (kein Grün: die jetzigen Bilder haben teils grüne Ränder)
- Gegner: in allen Feldern gleich groß, gleiche Kleidung, Füße auf gleicher Höhe
- kein Text, keine Nummern, keine Gitterlinien

## Beim Einbauen beachten

- Fackel: `grafik.js` dreht das schräge Bild gerade (`kipp: .42`). Mit dem neuen Bild muss das weg, und Größe und Lichtschein müssen neu ausgerichtet werden.
- Räuber: Das Spiel spiegelt ihn zufällig. Bei „getroffen“ zeigt es bisher das Bild „steht“, und es kennt nur ein Gehbild.
- Kokosnuss: Dasselbe Bild steckt auch im Wurfknopf, in der Anzeige oben, in der Startliste und in Momos Pfote.
