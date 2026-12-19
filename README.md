# Gartenhaus – parametrischer FreeCAD-Vorentwurf

Ein langgestreckter Geräteschuppen mit überdachten Arbeitsbereichen in Holzständerbauweise. Links drei Kompostbuchten, in der Mitte ein geschlossener Geräteraum (Tür vorne), rechts ein Pflanztisch mit zwei Regalböden. Durchgehendes Pultdach mit Gefälle nach hinten. Zusätzliche Pfosten unter der vorderen Dachkante; kein flächig befestigtes Fundament; erhöhter, demontierbarer Holzboden nur im Geräteraum.

## Modell öffnen und bearbeiten

1. Das Repository als ZIP herunterladen (**Code → Download ZIP**) und entpacken oder klonen.
2. `Gartenhaus.FCStd` in FreeCAD öffnen (erstellt und geprüft mit FreeCAD 1.0). Das Modell ist eine native Datei ohne benötigte Add-ons oder Python-Proxys.
3. Im Modellbaum **Parameter und Kennzahlen** doppelklicken. Die blauen Zellen B2–B31 enthalten die editierbaren Eingaben; die grünen Zellen ab B34 werden berechnet. Maße sind in mm und Winkel in Grad angegeben. Eine eingegebene Länge z. B. als `1400 mm` schreiben.
4. FreeCAD aktualisiert die abhängigen Körper und Kennzahlen. Zur 3D-Ansicht wechseln; Gruppen lassen sich im Modellbaum mit der Leertaste ein-/ausblenden. Bei Bedarf Ansicht → Standardansichten → Axonometrisch, anschließend Ansicht einpassen. Die symbolischen Einschlaghülsen sind zunächst ausgeblendet.
5. Änderungen am Modell speichern. Für gemeinsame reproduzierbare Änderungen die entsprechenden Werte auch in `parameter.json` übertragen und beide Dateien committen. Die FCStd-Datei verwendet beim Öffnen ausschließlich ihre eigene Parametertabelle; sie liest die JSON-Datei nicht automatisch.

### Modell neu generieren

`Gartenhaus.FCMacro` und `parameter.json` müssen im selben Ordner liegen. Die JSON-Datei enthält die versionierbaren Designparameter (mm bzw. Grad). Nach Änderungen an JSON in FreeCAD über **Makro → Makros…** das Makro ausführen (ggf. zuerst den Makro-Ordner auf das entpackte Projektverzeichnis einstellen). Das Makro erzeugt eine neue Datei `Gartenhaus.FCStd` im Projektordner; eine alte Version daher vorher schließen und ggf. sichern. Es überschreibt die generierte Datei, nicht die JSON-Datei.

Alternativ unter Linux mit einer Python-Installation, die die FreeCAD-Module laden kann (der genaue Bibliothekspfad ist installationsabhängig):

```bash
PYTHONPATH=/usr/lib/freecad/lib /usr/bin/python3 Gartenhaus.FCMacro
PYTHONPATH=/usr/lib/freecad/lib /usr/bin/python3 validate_model.py
```

Der Test öffnet die native Datei, prüft alle Einzelkörper auf gültige Geometrie, gleicht Dachabmessungen und Volumenformeln ab und prüft die Neuberechnung mit veränderten Maßen. Er speichert die Teständerungen nicht.

## Ausgangsentwurf

| Parameter | Maß |
|---|---:|
| Kompostbereich links | 3,00 m |
| Geräteraum Mitte | 4,00 m |
| Arbeitsbereich rechts | 3,00 m |
| Tiefe | 1,30 m |
| Dachüberstand vorne | 0,50 m |
| Dachüberstand hinten | 0,20 m |
| Seitliche Dachüberstände | nicht vorgesehen |
| Maximale Dachhöhe (Vorderkante) | 2,00 m |
| Dachneigung | 5° nach hinten |
| Gesamtbreite × Dachtiefe | 10,00 × 2,00 m |
| Überdachte Grundfläche | 20,00 m² |
| Geschlossene Grundfläche | 5,20 m² |
| Dachkante hinten | 1,825 m |
| Geräteraum – geometrisches Volumen | 9,877 m³ |
| Gesamt ohne Dachüberstände | 24,692 m³ |
| Gesamt inkl. Dachüberstände | 38,250 m³ |
| Boden: Holzabstand vom Gelände | 100 mm |
| Boden: Balkenhöhe (Platzhalter) | 60 mm |
| Boden: Holzbelag | 24 mm |
| Boden-Oberkante über Gelände | 184 mm |
| Türöffnung ab Boden (geometrisch) | 1516 mm |

Die Volumen sind geometrische äußere Hüllen von der Geländeebene bis zur Dachoberkante. Sie enthalten keine Abzüge für Bauteilstärken. Der rechtlich anzurechnende Bruttorauminhalt ist damit **nicht** bestimmt.

## Bemaßte PDF-Zeichnung aus FreeCAD

1. Arbeitsbereich **TechDraw** wählen und eine Zeichnungsseite aus einer A3-Querformatvorlage erstellen.
2. Modellgruppen **Holztragwerk**, **Geschlossener Geräteraum**, **Geräteraum – erhöhter Holzboden**, **Kompostbuchten**, **Pflanztisch und Regale**, **Pultdach** auswählen (Einschlaghülsen für oberirdische Ansichten weglassen). Über **Ansicht einfügen** bzw. **Projektionsgruppe einfügen** die gewünschten Ansichten erstellen. In FreeCAD 1.0 bietet die Ansichts-Funktion auch die Projektionsgruppe an.
3. Maßstab z. B. 1:50 einstellen und Vorder-, Rück-, Seiten- und Draufsicht sowie eine Isometrie anordnen. Für einen Grundriss das Dach aus der Quellenauswahl weglassen; für den Boden ggf. einen zusätzlichen Schnitt erzeugen.
4. In der Zeichnung die Maßkanten bzw. Eckpunkte auswählen und horizontale, vertikale und Winkelmaße hinzufügen. Bemaßungen kontrollieren und anordnen.
5. Zeichnungsseite aktivieren, dann **Datei → PDF exportieren** (oder Rechtsklick auf Zeichnungsseite → PDF exportieren). Bei mehreren Blättern jede Seite einzeln exportieren oder über **TechDraw → Alle Seiten drucken** den PDF-Drucker wählen. Die .FCStd-Datei speichert auch die Zeichnungsseiten und ihre Modellverweise.

## Modellierung und offene Entscheidungen

- Linke/rechte Seite in Vorderansicht; x läuft von links nach rechts, y von der vorderen Wand nach hinten, z=0 ist ein eben angenommenes Gelände. Die höchste Stelle ist die vordere Dachoberkante. Die Pfosten und Dachträger sind gruppierte, einzeln veränderbare native CAD-Körper. Pfosten und geneigte Körper folgen automatisch der Dachneigung.
- Als erster unverbindlicher Modellansatz: drei Pfostenreihen mit je sechs Pfosten, 13 Sparren, drei Kompostbuchten, mittige Tür (900 mm breit, Oberkante 1700 mm über Gelände) und zwei Regalflächen. Sämtliche exemplarischen Bauteilstärken und Möbelmaße sind in der Parametertabelle sichtbar. Der neue Boden reduziert die Türöffnung ab fertigem Boden auf rund 1516 mm. Die Zelle B51 zeigt die geometrische Höhe ab Boden; Zelle B49 zeigt die rechnerische vertikale Reserve zum Träger am vorderen Wandbereich.
- Die Dachhaut stellt den Umriss eines Trapezblechdaches als vereinfachte 30-mm-Hülle dar, keine exakten Blechprofile. Einschlaghülsen sind symbolische Volumenkörper, Schloss und Tür lediglich Platzhalter. Keine Bodenplatte; der Holzboden im Geräteraum ist auf punktförmigen, symbolischen Auflagern dargestellt. Seitenwände nur am Geräteraum, niedrige Kompostwände links; Arbeitsbereich rechts offen.
- Boden: sechs Balken, je drei symbolische lösbare Punktauflager, drei Belagsflächen mit Pfostenaussparungen und bündige Türschwelle. Die Holzteile liegen über dem Gelände; Lage und Ausführung der Auflager, Feuchte-/Holzschutz, Belüftung und Tragfähigkeit des Holzbodens sind noch zu klären. Der Belag ist flächig modelliert, nicht als einzelne zugeschnittene Dielen. Die Bruttohüllen bleiben unverändert; die Parametertabelle enthält zusätzlich das geometrische Volumen oberhalb des fertigen Bodens. Kein Nettoraumvolumen nach DIN.
- Keine Verbindungen, Aussteifung, Windsogverankerung, Entwässerung oder konstruktiven Holzschutzdetails geplant; Anschlüsse und Überschneidungen sind im Vorentwurf schematisch. Keine Materialbestellung oder Bauausführung nach diesen Querschnitten. Statik (einschließlich Wind-, Schnee- und Erdlasteinwirkungen), Baugrund, Befestigung, Holzschutz und Herstellervorgaben für die Dachneigung müssen fachlich beurteilt werden.
- Extreme Parameterkombinationen können ungültige Körper bzw. Kollisionen erzeugen. Insbesondere muss der vordere Überstand größer als der Pfostenquerschnitt sein, damit die vordere Pfostenreihe nicht mit der Wandpfostenreihe zusammenfällt. Auch Tür, Tisch und Regale müssen in die verfügbare lichte Höhe/Tiefe passen. Für die Bodenausschnitte müssen Pfostenhalbbreite ≥ Wandstärke und Gebäudetiefe > 2 × Pfostenbreite gelten. Boden und Türöffnung müssen zur Nutzung passen. Bei Änderungen diese Punkte sowie die Geometrie kontrollieren.
- Keine behördliche oder statische Freigabe. Die Zulässigkeit des Ersatzbaus und die Anrechnung der offenen überdachten Flächen sind vor der Ausführung mit den zuständigen Behörden abzuklären. Dieses Repository enthält keine personenbezogenen Grundstücksdaten.

## Dateistruktur

- `Gartenhaus.FCStd` – direkt in FreeCAD zu öffnendes parametrisches 3D-Modell
- `Gartenhaus.FCMacro` – reproduzierbarer Modellgenerator (Python)
- `parameter.json` – zentrale, versionierbare Designparameter für den Generator
- `validate_model.py` – Geometrie- und Parametrikprüfung
