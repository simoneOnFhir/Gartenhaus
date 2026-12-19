# Gartenhaus – parametrischer FreeCAD-Vorentwurf

Ein langgestreckter Geräteschuppen mit überdachten Arbeitsbereichen in Holzständerbauweise. Links drei Kompostbuchten, in der Mitte ein geschlossener Geräteraum (Tür vorne), rechts ein Pflanztisch mit zwei Regalböden. Durchgehendes Pultdach mit Gefälle nach hinten. Zusätzliche Pfosten unter der vorderen Dachkante; keine Bodenplatte.

## Modell öffnen und bearbeiten

1. Das Repository als ZIP herunterladen (**Code → Download ZIP**) und entpacken oder klonen.
2. `Gartenhaus.FCStd` in FreeCAD öffnen (erstellt und geprüft mit FreeCAD 1.0). Das Modell ist eine native Datei ohne benötigte Add-ons oder Python-Proxys.
3. Im Modellbaum **Parameter und Kennzahlen** doppelklicken. Die blauen Zellen B2–B26 enthalten die editierbaren Eingaben; die grünen Zellen ab B29 werden berechnet. Maße sind in mm und Winkel in Grad angegeben. Eine eingegebene Länge z. B. als `1400 mm` schreiben.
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

Die Volumen sind geometrische äußere Hüllen von der Geländeebene bis zur Dachoberkante. Sie enthalten keine Abzüge für Bauteilstärken. Der rechtlich anzurechnende Bruttorauminhalt ist damit **nicht** bestimmt.

## Modellierung und offene Entscheidungen

- Linke/rechte Seite in Vorderansicht; x läuft von links nach rechts, y von der vorderen Wand nach hinten, z=0 ist ein eben angenommenes Gelände. Die höchste Stelle ist die vordere Dachoberkante. Die Pfosten und Dachträger sind gruppierte, einzeln veränderbare native CAD-Körper. Pfosten und geneigte Körper folgen automatisch der Dachneigung.
- Als erster unverbindlicher Modellansatz: drei Pfostenreihen mit je sechs Pfosten, 13 Sparren, drei Kompostbuchten, mittige Tür (900 × 1700 mm) und zwei Regalflächen. Sämtliche exemplarischen Bauteilstärken und Möbelmaße sind in der Parametertabelle sichtbar. Die Türhöhe ist bewusst niedrig; die Zelle B44 zeigt die rechnerische vertikale Reserve zum Träger am vorderen Wandbereich.
- Die Dachhaut stellt den Umriss eines Trapezblechdaches als vereinfachte 30-mm-Hülle dar, keine exakten Blechprofile. Einschlaghülsen sind symbolische Volumenkörper, Schloss und Tür lediglich Platzhalter. Keine Bodenplatte. Seitenwände nur am Geräteraum, niedrige Kompostwände links; Arbeitsbereich rechts offen.
- Keine Verbindungen, Aussteifung, Windsogverankerung, Entwässerung oder konstruktiven Holzschutzdetails geplant; Anschlüsse und Überschneidungen sind im Vorentwurf schematisch. Keine Materialbestellung oder Bauausführung nach diesen Querschnitten. Statik (einschließlich Wind-, Schnee- und Erdlasteinwirkungen), Baugrund, Befestigung, Holzschutz und Herstellervorgaben für die Dachneigung müssen fachlich beurteilt werden.
- Extreme Parameterkombinationen können ungültige Körper bzw. Kollisionen erzeugen. Insbesondere muss der vordere Überstand größer als der Pfostenquerschnitt sein, damit die vordere Pfostenreihe nicht mit der Wandpfostenreihe zusammenfällt. Auch Tür, Tisch und Regale müssen in die verfügbare lichte Höhe/Tiefe passen. Bei Änderungen diese Punkte sowie die Geometrie kontrollieren.
- Keine behördliche oder statische Freigabe. Die Zulässigkeit des Ersatzbaus und die Anrechnung der offenen überdachten Flächen sind vor der Ausführung mit den zuständigen Behörden abzuklären. Dieses Repository enthält keine personenbezogenen Grundstücksdaten.

## Dateistruktur

- `Gartenhaus.FCStd` – direkt in FreeCAD zu öffnendes parametrisches 3D-Modell
- `Gartenhaus.FCMacro` – reproduzierbarer Modellgenerator (Python)
- `parameter.json` – zentrale, versionierbare Designparameter für den Generator
- `validate_model.py` – Geometrie- und Parametrikprüfung
