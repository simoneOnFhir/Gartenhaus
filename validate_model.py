"""Prüft die gespeicherte native FreeCAD-Datei und ihre Parametrik.
Ausführen mit einer Python-Installation, die FreeCAD und Part importieren kann.
Änderungen für den Test werden nicht gespeichert.
"""
from pathlib import Path
import math
import FreeCAD as App
import Part

path = Path(__file__).resolve().with_name('Gartenhaus.FCStd')
d = App.openDocument(str(path))
s = d.getObject('Parameters')

def close(actual, expected):
    assert math.isclose(actual, expected, rel_tol=1e-8, abs_tol=1e-6), (actual, expected)

def q(alias):
    return getattr(s, alias).Value

def check():
    d.recompute()
    shapes = [o for o in d.Objects if o.TypeId in ('Part::Wedge','Part::Box')]
    for o in shapes:
        assert not o.Shape.isNull() and o.Shape.isValid() and o.Shape.Volume > 0, o.Name
        assert not any('Invalid' in str(v) or 'Error' in str(v) for v in o.State), (o.Name,o.State)
    width = q('LeftWidth') + q('RoomWidth') + q('RightWidth')
    depth = q('Depth')
    front = q('FrontOver'); rear=q('RearOver')
    height=q('MaxHeight'); slope=math.tan(math.radians(q('Pitch')))
    bb=d.RoofSkin.Shape.BoundBox
    for a,b in [(bb.XMin,0),(bb.XMax,width),(bb.YMin,-front),(bb.YMax,depth+rear),(bb.ZMax,height)]: close(a,b)
    close(s.RoomVolume, q('RoomWidth')*depth*(height-(front+depth/2)*slope)/1e9)
    close(s.GrossVolume, width*(depth+front+rear)*(height-(depth+front+rear)/2*slope)/1e9)
    close(s.CoreVolume, width*depth*(height-(front+depth/2)*slope)/1e9)
    close(s.RoofArea, width*(depth+front+rear)/1e6)
    # Die Oberkante des Pultdachs ist vorne am höchsten.
    top = [v.Point for v in d.RoofSkin.Shape.Vertexes if abs(v.Point.y+front)<1e-6]
    close(max(v.z for v in top),height)
    top = [v.Point for v in d.RoofSkin.Shape.Vertexes if abs(v.Point.y-depth-rear)<1e-6]
    close(max(v.z for v in top),height-(depth+front+rear)*slope)
    print(f'{len(shapes)} gültige Körper | Raum {s.RoomVolume:.3f} m³ | gesamt {s.GrossVolume:.3f} m³ | Dach {s.RoofArea:.2f} m²')

check()
# Alle Hauptparameter in einem zweiten Szenario ändern; kein Regenerationsmakro.
for cell,value in {'B2':'3200 mm','B3':'4200 mm','B4':'2800 mm','B5':'1450 mm','B6':'650 mm','B7':'300 mm','B8':'2200 mm','B9':'7 deg'}.items():
    s.set(cell,value)
check()
App.closeDocument(d.Name)
print('OK: native Datei geöffnet, Geometrie und Formeln nach Änderung geprüft.')
