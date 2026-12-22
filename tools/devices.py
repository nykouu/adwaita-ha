#!/usr/bin/env python3
"""Draws the device icons GNOME has none for, in its symbolic style, into tools/devices/.

Usage: devices.py  (needs skia-pathops and fonttools)

A 16 px frame, 2 px round lines, rounded corners. Each icon is a list of:
  S(path, width=2)  a line        F(path)  a filled shape
  X(path, width=0)  cut out of what came before, as a line when a width is given
"""
import math, pathlib
from fontTools.svgLib.path import parse_path
from pathops import LineCap, LineJoin, Path, PathOp, PathVerb, op, simplify

K = 256  # drawn this much larger: outlines of lines are only as exact as the scale
OUT = pathlib.Path(__file__).parent / "devices"
S = lambda d, w=2: ("S", d, w)
F = lambda d: ("F", d, 0)
X = lambda d, w=0: ("X", d, w)
n = lambda v: f"{v:.3f}".rstrip("0").rstrip(".")


def C(x, y, r):
    return f"M{n(x-r)} {n(y)}a{n(r)} {n(r)} 0 1 0 {n(2*r)} 0a{n(r)} {n(r)} 0 1 0 {n(-2*r)} 0z"


def R(x, y, w, h, r):
    a = f"a{n(r)} {n(r)} 0 0 1 "
    return (f"M{n(x+r)} {n(y)}h{n(w-2*r)}{a}{n(r)} {n(r)}v{n(h-2*r)}{a}{n(-r)} {n(r)}"
            f"h{n(2*r-w)}{a}{n(-r)} {n(-r)}v{n(2*r-h)}{a}{n(r)} {n(-r)}z")


def turn(d, angle):
    """A path turned around the middle."""
    return ("turn", d, angle)


def path(d):
    angle = 0
    if isinstance(d, tuple):
        _, d, angle = d
    p = Path()
    parse_path(d, p.getPen(glyphSet=None))
    if angle:
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        p = p.transform(c, s, -s, c, 8 - 8 * c + 8 * s, 8 - 8 * s - 8 * c)
    return p.transform(K, 0, 0, K, 0, 0)


def build(parts):
    done = Path()
    for kind, d, width in parts:
        p = path(d)
        if width:
            p.stroke(width * K, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN, 4)
        p.convertConicsToQuads(1)
        p.simplify(fix_winding=True)
        done = op(done, p, PathOp.DIFFERENCE if kind == "X" else PathOp.UNION, fix_winding=True)
    return done


def svg(p):
    out = []
    for verb, pts in p:
        pts = [f"{n(round(x / K, 2))} {n(round(y / K, 2))}" for x, y in pts]
        out.append({PathVerb.MOVE: "M", PathVerb.LINE: "L", PathVerb.QUAD: "Q", PathVerb.CUBIC: "C", PathVerb.CLOSE: "Z"}[verb] + " ".join(pts))
    return "".join(out)


OFF = [X("M1 1L15 15", 4.2), S("M2 2L14 14")]
off = lambda icon: [*icon, *OFF]
ROD = F(R(1, 1, 14, 2, 1))
GROUND = F(R(1, 13, 14, 2, 1))
BULB = [S("M6 11V9.6A4.5 4.5 0 1 1 10 9.6V11z"), F(R(5, 13.5, 6, 2, 1))]
BLADE = "M7 5.700C5.700 4.200 5.700 1.700 7.700.8c2.500-1.100 5.300.300 5.900 2.700-2.300-.1-3.700.7-4.300 2.500a2.750 2.750 0 0 0-2.300-.3z"
FAN = [*(F(turn(BLADE, a)) for a in (0, 120, 240)), F(C(8, 8, 1.5))]
FRAME = S(R(2, 2, 12, 12, 2))
DROP = "M8 2.300C6.200 5 4 7.200 4 10a4 4 0 0 0 8 0C12 7.200 9.800 5 8 2.300z"
WALK = [F(C(9, 2.2, 1.8)), S("M8.300 6.300L7 10l2.700 1.800.3 2.700M6.800 10.500L5.800 12.700 3.700 14.300M8.200 6.300L5.300 7.300 4.500 9.700M8.700 6.300l1.600 2.200 2.200.3", 1.8)]
PLUG = [S("M6 2v4M10 2v4M8 12v3"), F("M4 5h8a1 1 0 0 1 1 1v1.500a5 5 0 0 1-10 0V6a1 1 0 0 1 1-1z")]
HUMID = [S("M3 8h10v5a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"), S("M6 5.200C4.900 4.200 7 3 6 1.500M10 5.200C8.900 4.200 11 3 10 1.500", 1.75)]
BOILER = [S(R(4, 2, 8, 10, 3)), F(C(8, 7, 1.5)), S("M6 13v1.500M10 13v1.500")]
CAST = [S("M2 5V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v8a1 1 0 0 1-1 1h-3"), S("M2 8.200A4.800 4.800 0 0 1 6.800 13", 1.75), F("M1 11a3 3 0 0 1 3 3H2a1 1 0 0 1-1-1z")]
SPEAKER = [S(R(4, 2, 8, 12, 2)), F(C(8, 5.2, 1.1)), F(C(8, 9.9, 2.3)), X(C(8, 9.9, 0.8))]
REMOTE = [S(R(5, 2, 6, 12, 2)), F(C(8, 5.2, 1.1)), F(R(7, 7.5, 2, 3.5, 1))]
VIDEO = [S(R(2, 4, 8, 8, 2)), F("M12 7l2.400-1.900c.7-.5 1.600 0 1.600.8v4.200c0 .8-.9 1.300-1.600.8L12 9z")]
SHIELD = "M8 2l5 1.700v4c0 3.100-2.100 5.200-5 6.300-2.900-1.100-5-3.200-5-6.300v-4z"
SOLID = [F(SHIELD), S(SHIELD)]
RING = S(C(8, 8, 6))
MACHINE = S(R(3, 2, 10, 12, 2))
GATEPOSTS = F(R(1, 3, 2, 12, 1) + R(13, 3, 2, 12, 1))
HOUSE = S("M2 14V6.200L8 2.500l6 3.700V14")
DOORWAY = [S("M4 14V3a1 1 0 0 1 1-1h6a1 1 0 0 1 1 1v11"), GROUND]
VALVE = [S("M8 9V4M4.500 4h7"), F(R(0.5, 8, 2, 7, 1) + R(13.5, 8, 2, 7, 1) + R(1.5, 9.5, 13, 4, 0.5))]

ICONS = {
    # light
    "lightbulb": BULB,
    "lightbulb-off": off(BULB),
    "ceiling-light": [S("M8 1v4"), S("M2.500 10.500a5.500 5.500 0 0 1 11 0z"), F("M5.500 12.500h5a2.500 2.500 0 0 1-5 0z")],
    "lamp": [F("M5.600 1h4.800a1 1 0 0 1 .95.68L13.300 7a.75.75 0 0 1-.7 1H3.400a.75.75 0 0 1-.7-1l1.950-5.320A1 1 0 0 1 5.600 1z"), S("M8 8v5.500"), F(R(4, 13, 8, 2, 1))],
    "floor-lamp": [F("M6.200.5h3.600a1 1 0 0 1 .95.68l1.250 3.400a.7.7 0 0 1-.66.920H4.660A.7.7 0 0 1 4 4.580l1.250-3.400A1 1 0 0 1 6.200.5z"), S("M8 5.500v8"), F(R(4.5, 13.5, 7, 2, 1))],
    # windows and doors
    "curtains": [ROD, F("M2 4h5.200c0 4.200-1.200 6.300-3.200 7.300V14a1 1 0 0 1-1 1H2a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1zM14 4H8.800c0 4.200 1.200 6.300 3.200 7.300V14a1 1 0 0 0 1 1h1a1 1 0 0 0 1-1V5a1 1 0 0 0-1-1z")],
    "curtains-closed": [ROD, F(R(1, 4, 6.5, 11, 1) + R(8.5, 4, 6.5, 11, 1))],
    "blinds": [ROD, F(R(2, 4, 12, 2, 0.75)), S("M12 6v5.500", 1.25), F(C(12, 12.5, 1.5))],
    "blinds-closed": [ROD, *(F(R(2, y, 12, 2, 0.75)) for y in (4, 7, 10, 13))],
    "roller-shade": [ROD, F(R(2, 4, 12, 3, 0.75)), S("M8 7v3", 1.25), F(C(8, 11, 1.5))],
    "roller-shade-closed": [ROD, F(R(2, 4, 12, 8, 0.75)), S("M8 12v1.500", 1.25), F(C(8, 14.2, 1.3))],
    "shutter": [FRAME, F(R(4, 4, 8, 1.5, 0.5))],
    "shutter-closed": [FRAME, *(F(R(4, y, 8, 1.5, 0.5)) for y in (4, 6.17, 8.33, 10.5))],
    "window-closed": [FRAME, S("M8 3v10M3 8h10")],
    "window-open": [S(R(6, 2, 8, 11, 1.5)), S("M6 3L2 5.300v9.200l4-1.800")],
    "door-closed": [*DOORWAY, F(C(9.2, 8.5, 1.1))],
    "door-open": [*DOORWAY, F("M4 2l4.300 1.700a1 1 0 0 1 .7.950V14H4z"), X(C(7, 9, 0.9))],
    "garage-closed": [HOUSE, *(F(R(4.5, y, 7, 1.5, 0.5)) for y in (8, 10.5, 13))],
    "garage-open": [HOUSE, F(R(4.5, 8, 7, 1.5, 0.5))],
    "gate-closed": [GATEPOSTS, S("M3 6h10M3 12h10"), S("M6.200 5v8M9.800 5v8", 1.75)],
    "gate-open": [GATEPOSTS, S("M3 6h2.300v6H3M13 6h-2.300v6H13", 1.75)],
    # climate
    "thermostat": [S("M3.760 12.240A6 6 0 1 1 12.240 12.240"), S("M8 8l2.500-2.500"), F(C(8, 8, 1.75)), F(R(6, 13, 4, 2, 1))],
    "thermometer": [S("M6 9.300V3.500a2 2 0 0 1 4 0v5.800a3 3 0 1 1-4 0z"), F(C(8, 11.5, 1.4)), F(R(7.4, 6, 1.2, 5, 0.6))],
    "snowflake": [*(S(turn("M8 1.200v13.600", a), 1.5) for a in (0, 60, 120)), *(S(turn("M6.200 2l1.800 1.800L9.800 2", a), 1.4) for a in range(0, 360, 60))],
    "fire": [F("M8.600.7C9 3.300 13.200 5.200 13.200 10a5.200 5.200 0 0 1-10.400 0c0-2.200.9-3.700 2.100-4.700.1 1.300.7 2.100 1.500 2.300C6 5 6.700 2.400 8.600.7z"), X("M8.100 9c1.100 1.200 1.900 1.900 1.900 3a1.900 1.900 0 0 1-3.800 0c0-1.100.8-1.800 1.900-3z")],
    "fan": FAN,
    "fan-off": off(FAN),
    "humidifier": HUMID,
    "humidifier-off": off(HUMID),
    "air-filter": [FRAME, *(S(f"M5.200 {y}c.9-.9 1.900.9 2.800 0s1.900.9 2.800 0", 1.25) for y in (5.6, 8, 10.4))],
    "air-conditioner": [S(R(2, 3, 12, 5, 1)), S("M4.500 11.200v1M8 11.200v2.800M11.500 11.200v1")],
    "radiator": [F(R(1, 3, 2.6, 11, 1.3) + R(4.8, 3, 2.6, 11, 1.3) + R(8.6, 3, 2.6, 11, 1.3) + R(12.4, 3, 2.6, 11, 1.3)), F(R(2, 5, 12, 1.5, 0)), F(R(2, 10.5, 12, 1.5, 0))],
    "water-boiler": BOILER,
    "water-boiler-off": off(BOILER),
    # sensors
    "water": [S(DROP)],
    "water-off": off([S(DROP)]),
    "humidity": [F(DROP), S(DROP), X(C(6.2, 8.3, 1.05)), X(C(9.8, 11.7, 1.05)), X("M10 8.100L6 11.900", 1.1)],
    "motion": WALK,
    "motion-off": off(WALK),
    "smoke-detector": [RING, F(C(8, 8, 2))],
    "plug": PLUG,
    "plug-off": off(PLUG),
    "socket": [S(R(2, 2, 12, 12, 3)), F(C(5.7, 8, 1.2)), F(C(10.3, 8, 1.2))],
    "bolt": [F("M9.300 1.500L3.700 8.300h4L6.700 14.500l5.600-6.800h-4z"), S("M9.300 1.500L3.700 8.300h4L6.700 14.500l5.600-6.800h-4z", 1)],
    "gauge": [S("M2.800 12a6.200 6.200 0 1 1 10.400 0"), S("M8 9L5.800 5.800"), F(C(8, 9, 1.75))],
    "molecule": [S("M4.500 5.500l6 6M4.500 5.500L11.500 4", 1.5), F(C(4.5, 5.5, 2.75)), F(C(11.8, 3.8, 2.1)), F(C(10.8, 11.8, 2.75))],
    "leaf": [S("M4 12.500C1.500 7 6 2.500 13.500 2.500c.3 7.500-4 11.700-9.500 10z"), S("M1.800 14.600C4 11.500 6.300 9.200 9 7.300", 1.75)],
    "check": [RING, S("M5.500 8.300l1.800 1.800 3.300-3.900", 1.75)],
    "alert": [RING, F(R(7, 4.4, 2, 4.6, 1)), F(C(8, 11, 1.1))],
    "cross": [RING, S("M6.100 6.100l3.800 3.800M9.900 6.100L6.100 9.900", 1.75)],
    # sound and picture
    "cast": CAST,
    "cast-connected": [*CAST, F("M5 5h6.500a.5.5 0 0 1 .5.5v5a.5.5 0 0 1-.5.5H9.800A7.500 7.500 0 0 0 5 6.200z")],
    "cast-off": off(CAST),
    "speaker": SPEAKER,
    "speaker-off": off(SPEAKER),
    "tv-off": off([S(R(2, 2, 12, 9, 2)), F(R(4, 13, 8, 2, 1))]),
    "remote": REMOTE,
    "remote-off": off(REMOTE),
    "video": VIDEO,
    "video-off": off(VIDEO),
    # appliances
    "coffee-maker": [S("M13 2H4a1 1 0 0 0-1 1v11h10"), F("M8.500 3h2v2.500a1 1 0 0 1-2 0z"), F("M6 7.500h7a1 1 0 0 1 1 1c0 1.700-.8 3-2 3.500H7.500C6.500 11.500 6 10.500 6 9.500z")],
    "kettle": [S("M5 5h5.500L12 14H3.500z"), F(R(5, 1.5, 5.5, 2, 1)), S("M11 6.500c3.500-.5 4 3.500 1 4.500", 1.75)],
    "washing-machine": [S(R(2, 2, 12, 12, 2)), S(C(8, 9.3, 2.3), 1.75), F(C(5, 4.7, 0.9)), F(R(8, 4, 3.5, 1.4, 0.7))],
    "dryer": [S(R(2, 2, 12, 12, 2)), F(C(8, 9.2, 3.2)), X("M5.900 9.200c.7-.8 1.400.8 2.100 0s1.400.8 2.100 0", 1.1), F(C(5, 4.6, 0.8)), F(C(7.4, 4.6, 0.8))],
    "dishwasher": [MACHINE, F(R(5, 4, 6, 1.5, 0.75)), F("M8 6.700c-1 1.400-2 2.300-2 3.600a2 2 0 0 0 4 0c0-1.300-1-2.200-2-3.600z")],
    "fridge": [S(R(4, 2, 8, 12, 2)), S("M5 7h6", 1.75), F(R(6, 3.8, 1.3, 1.8, 0.6)), F(R(6, 8.9, 1.3, 2.8, 0.6))],
    "stove": [FRAME, *(F(C(x, 4.8, 0.85)) for x in (5.2, 8, 10.8)), F(R(4.5, 7, 7, 4.5, 1))],
    "microwave": [S(R(2, 4, 12, 8, 2)), F(R(4.5, 6.3, 5, 3.4, 0.75)), F(C(11.6, 7, 0.8)), F(C(11.6, 9.2, 0.8))],
    "robot-vacuum": [RING, S("M5.300 6.300a3.800 3.800 0 0 1 5.400 0", 1.5), F(C(8, 9.8, 1.3))],
    "robot-mower": [S("M2.500 9.500V9a4 4 0 0 1 4-4H9c3 0 4.800 2 4.800 5"), S("M8 12.500h1.500"), F(C(4.6, 12, 2.6)), F(C(12.4, 12.8, 1.8)), X(C(4.6, 12, 0.9))],
    # rooms and around the house
    "sofa": [S("M4 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"), F(R(0.5, 7, 3, 6.5, 1.5) + R(12.5, 7, 3, 6.5, 1.5)), F(R(2, 9.5, 12, 4, 1)), F(R(2, 12.5, 2, 2.5, 0.75) + R(12, 12.5, 2, 2.5, 0.75))],
    "bed": [S("M2 3v11M2 11.500h12M14 14V9.500a2 2 0 0 0-2-2H8.500v4"), F(C(5.3, 8, 1.75))],
    "cutlery": [S("M2.700 1.800v3.400a1.800 1.800 0 0 0 3.600 0V1.800", 1.5), S("M4.500 1.800v3", 1.25), S("M4.500 7v7"), F("M12.500 1.500a.5.5 0 0 0-.8-.4C9.700 2.700 9 5.500 9 9a1 1 0 0 0 1 1h.5v4a1 1 0 0 0 2 0z")],
    "shower": [S("M3 14V4.500a2.500 2.500 0 0 1 5 0V5"), F("M4.700 8.500a3.800 3.800 0 0 1 7.600 0z"), S("M6 11v.4M8.500 11v.4M11 11v.4M6 14v.4M8.500 14v.4M11 14v.4", 1.5)],
    "toilet": [F(R(2, 1, 4, 9, 1)), F("M2 8h11a1 1 0 0 1 1 1c0 2.200-1.500 3.900-3.500 4.500V14a1 1 0 0 1-1 1H5.500a1 1 0 0 1-1-1v-1.500C3 11.500 2 10 2 8z")],
    "bathtub": [S("M3 8V3.500a1.500 1.500 0 0 1 3 0", 1.75), F("M1.500 8h13a.5.5 0 0 1 .5.5v1a4 4 0 0 1-4 4H5a4 4 0 0 1-4-4v-1a.5.5 0 0 1 .5-.5z"), S("M4 13.500v.8M12 13.500v.8")],
    "car": [S("M3.300 7.500l1-3.100A2 2 0 0 1 6.200 3h3.600a2 2 0 0 1 1.900 1.400l1 3.100"), F(R(1, 7, 14, 5, 1.5)), F(R(2, 10.5, 3, 4, 1) + R(11, 10.5, 3, 4, 1)), X(C(4, 9.4, 1)), X(C(12, 9.4, 1))],
    "charging-station": [S("M3 14V3a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v11"), F(R(1, 13, 10, 2, 1)), F("M6.700 4L4.500 8h1.300l-.5 3 2.200-4H6.200z"), S("M10 8h1v3a1.200 1.200 0 0 0 2.500 0V6L12 4", 1.5)],
    "solar-panel": [S("M4.200 7h7.600l1.700 7h-11z"), S("M8 7v7M3.500 10.500h9", 1.25), S("M8 1.500V3M3.800 2.500l.8 1.200M12.200 2.500l-.8 1.200", 1.5)],
    "power-pole": [S("M6.700 2L3.800 14.500M9.300 2l2.900 12.500M6.700 2h2.600", 1.75), S("M2.500 5.500h11M5 9.500h6M5 9.500l6.500 4.500M11 9.500L4.500 14", 1.5)],
    "router": [S(R(2, 9, 12, 5, 1.5)), F(C(5, 11.5, 0.9)), S("M11 9V6.500"), S("M8.300 4.300a3.800 3.800 0 0 1 5.400 0", 1.5)],
    "valve-open": VALVE,
    "valve-closed": off(VALVE),
    # safety
    "shield": [S(SHIELD)],
    "shield-home": [*SOLID, X("M8 4.400l3 2.700v3.700H5V7.100z")],
    "shield-lock": [*SOLID, X(R(5.3, 7.2, 5.4, 3.9, 0.8)), X("M6.600 7.200V6a1.400 1.400 0 0 1 2.800 0v1.200", 1.2)],
    "shield-night": [*SOLID, X("M7.700 4.500a3.400 3.400 0 1 0 3.700 4.900 3.500 3.500 0 0 1-3.700-4.900z")],
    "shield-away": [*SOLID, X("M8 4.600v6M5 8.600L8 6.700l3 1.900", 1.4), X("M6.800 11h2.400", 1.1)],
    "shield-half": [S(SHIELD), F("M8 2v12c-2.900-1.100-5-3.200-5-6.300v-4z")],
    "shield-off": off([S(SHIELD)]),
    "lock-alert": [F(R(3, 7, 10, 8, 1.5)), S("M5 7V5a3 3 0 0 1 6 0v2"), X(R(7.2, 8.4, 1.6, 3.2, 0.8)), X(C(8, 13, 0.95))],
    "bell-ring": [F("M8 2a4 4 0 0 1 4 4c0 2.500.5 4 1.400 4.900.5.5.1 1.300-.6 1.300H3.200c-.7 0-1.100-.8-.6-1.300C3.500 10 4 8.500 4 6a4 4 0 0 1 4-4z"), F("M6 13.500h4a2 2 0 0 1-4 0z"), S("M1.300 5.500A6 6 0 0 1 3 2M14.700 5.500A6 6 0 0 0 13 2", 1.5)],
    "doorbell": [S(R(4, 2, 8, 12, 2)), F(C(8, 9.7, 2)), F(R(6.3, 4.2, 3.4, 1.5, 0.75))],
    "siren": [F("M2 5.500h2.500L10.500 2a.75.75 0 0 1 1.100.7v10.100a.75.75 0 0 1-1.100.7L4.500 10H2a1 1 0 0 1-1-1V6.500a1 1 0 0 1 1-1z"), S("M4.200 10l1 3.800"), S("M13.700 5.600a3 3 0 0 1 0 4.300", 1.5)],
    # interface
    "toggle-on": [F(R(1, 4, 14, 8, 4)), X(C(11, 8, 2.5))],
    "toggle-off": [S(R(2, 5, 12, 6, 3)), F(C(5.2, 8, 1.7))],
    "chart": [FRAME, S("M5.500 8.300v2.200M8 5.500v5M10.500 7v3.500", 1.6)],
    "wrench": [F(C(11, 5, 4)), S("M9.500 6.500L3.500 12.500", 3), X("M11.500 4.500L15.500.5", 2.6)],
    "shapes": [F("M8 1.700L10.800 6.300H5.200z"), S("M8 1.700L10.800 6.300H5.200z", 1), F(R(1.3, 9, 5.6, 5.6, 1)), F(C(12, 11.8, 2.9))],
}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, parts in ICONS.items():
        (OUT / f"{name}-symbolic.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16"><path fill="#2e3436" d="{svg(build(parts))}"/></svg>\n')
    print(len(ICONS), "icons")
