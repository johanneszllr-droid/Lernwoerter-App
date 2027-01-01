# Kokosburg: Bilder, die wir als sauberes 2D brauchen

Hier sammeln wir, bis 16 Bilder zusammen sind. Dann entsteht daraus in einem Rutsch ein Sprite-Sheet mit 4 × 4 Feldern.

**Warum:** Freistehende Dinge drehen sich im Spiel immer zum Spieler, Wandschmuck klebt flach an der Wand. Schräg gezeichnete Bilder wirken deshalb fehl am Platz. Gerade von vorne gezeichnet passt ein einziges Bild für alle Richtungen.

Stand: 01.01.2027, geprüft an der Kokosburg-Fassung vom 31.12.2026.

## Sprite-Sheet 1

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

## Passt schon, kein neues Bild nötig

Steuerrad, Rettungsring, Wappenschild, Goldmaske, Seekarte, Globus, Laterne, Banane, Stinkefisch, Hafenbild im Fenster.

Die Piraten, der Käpten und Momo sind hier noch nicht geprüft.

## Vorgaben für das Sprite-Sheet

- 4 × 4 gleich große, quadratische Felder, ein Gegenstand je Feld, mittig und mit Abstand zum Rand
- genau von vorne (Kanone: genau von der Seite), ohne Perspektive und ohne sichtbare Ober- oder Seitenflächen
- gemalter Comic-Stil mit dunkler Umrisslinie, wie die jetzigen Bilder
- gleichmäßiges Licht, kein Schatten auf dem Boden und kein Lichtschein um die Fackel: beides macht das Spiel selbst
- durchsichtiger Hintergrund, sonst einfarbig Magenta (kein Grün: die jetzigen Bilder haben teils grüne Ränder)
- kein Text, keine Nummern, keine Gitterlinien

## Beim Einbauen beachten

- Fackel: `grafik.js` dreht das schräge Bild gerade (`kipp: .42`). Mit dem neuen Bild muss das weg, und Größe und Lichtschein müssen neu ausgerichtet werden.
- Kokosnuss: Dasselbe Bild steckt auch im Wurfknopf, in der Anzeige oben, in der Startliste und in Momos Pfote.
