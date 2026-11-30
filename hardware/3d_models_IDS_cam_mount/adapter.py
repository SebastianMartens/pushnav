"""Adapterplatte + Prismenschiene (Synta/Orion-Sucherschuh) fuer IDS uEye USB3 CP.
Koordinaten = Kamera-STEP: X quer, Y oben (Kameraunterseite bei y=-14.5), Z optische Achse (+Z = Objektiv).
Alle Masse in mm. Parameter unten anpassen (v.a. Schienenmasse an eigenem Schuh nachmessen!)."""
import math, sys
import cadquery as cq

# ---------- Kamera (aus STEP gemessen) ----------
CAM_BOTTOM_Y = -14.5
CAM_HOLES = [(-12, 2), (12, 2), (-12, -23), (12, -23)]   # (x, z) M3-Gewinde in Unterseite
CAM_WIDTH = 29.0

# ---------- Platte ----------
PLATE_T = 5.0          # Dicke
PLATE_W = 33.0         # Breite (> Kamera 29, damit Senkungen Ø6.5 bei x=±12 geschlossen bleiben)
Z_FRONT, Z_BACK = 7.0, -33.0
CAM_CLEAR_D = 3.4      # Durchgang M3
CB_D, CB_DEPTH = 6.5, 2.0   # Senkung fuer M3 ISO 7380 (Kopf 5.7 x 1.65)  -> Schraube M3x6

# ---------- Prismenschiene (Synta/Orion-Sucherschuh) ----------
RAIL_W_BOTTOM = 31.0   # Breite unten (breiteste Stelle)  <-- NACHMESSEN
RAIL_H = 10.0          # Hoehe (Flanken laufen mit 60 Grad bis oben durch -> oben 19.45 mm)
SCREW_RECESS = RAIL_H - 7.0  # Senkkopf tiefer gesetzt, damit weiter M3x10 (3 mm Eingriff in Platte) passt
RAIL_ANGLE = 60.0      # Flankenwinkel zur Grundflaeche  <-- NACHMESSEN
RAIL_CHAMFER = 0.6
RAIL_SCREWS_Z = [-29.0, 3.0]  # 2x M3 Senkkopf (ISO 10642) M3x10, mittig
RAIL_PILOT_D = 2.5     # Kernloch in Platte (selbstschneidend in PLA/PETG bzw. M3 schneiden)
PILOT_DEPTH = 4.0      # 1 mm Restwand nach oben

L = Z_FRONT - Z_BACK
y_pt, y_pb = CAM_BOTTOM_Y, CAM_BOTTOM_Y - PLATE_T          # Platte oben/unten
y_rt, y_rb = y_pb, y_pb - RAIL_H                            # Schiene oben/unten
off = RAIL_H / math.tan(math.radians(RAIL_ANGLE))
wb, wt = RAIL_W_BOTTOM / 2, RAIL_W_BOTTOM / 2 - off

def cyl_y(x, z, d, y0, h):  # Zylinder entlang +Y ab y0
    return cq.Solid.makeCylinder(d / 2, h, cq.Vector(x, y0, z), cq.Vector(0, 1, 0))

# Platte
plate = cq.Workplane().add(cq.Solid.makeBox(PLATE_W, PLATE_T, L, cq.Vector(-PLATE_W/2, y_pb, Z_BACK)))
plate = plate.edges("|Y").fillet(1.5)
for x, z in CAM_HOLES:
    plate = plate.cut(cyl_y(x, z, CAM_CLEAR_D, y_pb - 1, PLATE_T + 2)).cut(cyl_y(x, z, CB_D, y_pb - 1, CB_DEPTH + 1))
for z in RAIL_SCREWS_Z:
    plate = plate.cut(cyl_y(0, z, RAIL_PILOT_D, y_pb - 1, PILOT_DEPTH + 1))

# Schiene (Trapez, unten breit)
c = RAIL_CHAMFER
pts = [(-wb + c, y_rb), (wb - c, y_rb), (wb, y_rb + c), (wt, y_rt), (-wt, y_rt), (-wb, y_rb + c)]
rail = cq.Workplane("XY", origin=(0, 0, Z_BACK)).polyline(pts).close().extrude(L)
rail = rail.faces("<Z or >Z").edges("|X").chamfer(0.5)
for z in RAIL_SCREWS_Z:
    rail = rail.cut(cyl_y(0, z, 3.4, y_rb - 1, RAIL_H + 2))
    if SCREW_RECESS > 0:
        rail = rail.cut(cyl_y(0, z, 6.8, y_rb - 1, SCREW_RECESS + 1))
    cone = cq.Solid.makeCone(3.25 + 1, 0, 3.25 + 1, cq.Vector(0, y_rb + SCREW_RECESS - 1, z), cq.Vector(0, 1, 0))  # 90-Grad-Senkung Ø6.5 fuer M3 ISO 10642
    rail = rail.cut(cq.Workplane().add(cone))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    cq.exporters.export(plate, f"{out}/kameraplatte.step"); cq.exporters.export(plate, f"{out}/kameraplatte.stl")
    cq.exporters.export(rail, f"{out}/prismenschiene.step"); cq.exporters.export(rail, f"{out}/prismenschiene.stl")
    print("Schiene: unten %.2f, oben %.2f, Hoehe %.1f" % (2*wb, 2*wt, RAIL_H))
