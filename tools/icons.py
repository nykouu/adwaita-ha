#!/usr/bin/env python3
"""Builds custom_components/adwaita/frontend/icons.js from icons.txt.

Icons named own/... are drawn by devices.py: run that first after changing it.

Usage: icons.py path/to/adwaita-icon-theme path/to/@mdi/js
"""
import json, pathlib, re, sys
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).parent
theme, mdi = map(pathlib.Path, sys.argv[1:3])
MDI = dict(re.findall(r'export var (mdi\w+) = "([^"]+)"', (mdi / "mdi.js").read_text()))
FILES = {p.name.removesuffix("-symbolic.svg"): p for p in (theme / "Adwaita/symbolic").glob("*/*-symbolic.svg")}
OWN = {f"own/{p.name.removesuffix('-symbolic.svg')}": p for p in (HERE / "devices").glob("*.svg")}  # see devices.py
FILES |= OWN
num = lambda e, k, d=0: float(e.get(k, d))


# Home Assistant's weather states, for the weather card's own drawings
WEATHER = {
    "sunny": "weather-clear", "clear-night": "weather-clear-night", "cloudy": "weather-overcast",
    "partlycloudy": "weather-few-clouds", "partlycloudy-night": "weather-few-clouds-night", "fog": "weather-fog",
    "rainy": "weather-showers-scattered", "pouring": "weather-showers", "hail": "weather-showers",
    "snowy": "weather-snow", "snowy-rainy": "weather-snow", "lightning": "weather-storm",
    "lightning-rainy": "weather-storm", "windy": "weather-windy", "windy-variant": "weather-windy",
}


def shapes(e, drawn=True):
    """The [path, opacity] pairs of a drawing; fails on what it cannot carry over."""
    tag = e.tag.split("}")[-1]
    style = dict(p.split(":", 1) for p in (e.get("style") or "").replace(" ", "").split(";") if ":" in p)
    get = lambda k: style.get(k, e.get(k))
    if tag in ("defs", "metadata", "namedview", "title", "clipPath", "mask", "filter") or get("display") == "none":
        return
    if e.get("transform"):
        raise ValueError("transform")
    if get("stroke") not in (None, "none"):
        raise ValueError("stroke")
    if tag == "path":
        d = e.get("d")
    elif tag == "circle":
        x, y, r = num(e, "cx"), num(e, "cy"), num(e, "r")
        d = f"M{x-r:g} {y:g}a{r:g} {r:g} 0 1 0 {2*r:g} 0a{r:g} {r:g} 0 1 0 {-2*r:g} 0z"
    elif tag == "rect":
        x, y, w, h = (num(e, k) for k in ("x", "y", "width", "height"))
        rx = num(e, "rx", e.get("ry", 0)); ry = num(e, "ry", rx)
        a = f"a{rx:g} {ry:g} 0 0 1 "
        d = (f"M{x+rx:g} {y:g}h{w-2*rx:g}{a}{rx:g} {ry:g}v{h-2*ry:g}{a}{-rx:g} {ry:g}h{2*rx-w:g}{a}{-rx:g} {-ry:g}v{2*ry-h:g}{a}{rx:g} {-ry:g}z"
             if rx else f"M{x:g} {y:g}h{w:g}v{h:g}h{-w:g}z")
    else:
        d = None
        if tag not in ("svg", "g"):
            raise ValueError(tag)
    if d and get("fill") != "none":
        o = float(get("opacity") or 1) * float(get("fill-opacity") or 1)
        yield [re.sub(r"\s+", " ", d).strip(), o, get("fill-rule") == "evenodd"]
    for c in e:
        yield from shapes(c)


if __name__ == "__main__":
    out, problems = {}, []
    for line in (HERE / "icons.txt").read_text().splitlines():
        if not line or line[0] == "#":
            continue
        ours, gnome = line.split(" = ")
        key = "mdi" + "".join(p[:1].upper() + p[1:] for p in ours.split("-"))
        try:
            if key not in MDI:
                raise ValueError("not in mdi")
            if gnome not in FILES:
                raise ValueError("not in GNOME's set")
            root = ET.parse(FILES[gnome]).getroot()
            box = [float(v) for v in (root.get("viewBox") or f"0 0 {num(root,'width'):g} {num(root,'height'):g}").split()]
            if any(abs(a - b) > 0.05 for a, b in zip(box, (0, 0, 16, 16))):
                raise ValueError(f"viewBox {box}")
            parts = list(shapes(root))
            # a relative start counts from the previous path once joined, so reset it
            join = lambda ps: "".join(("M0 0" if p[0][0] == "m" else "") + p[0] for p in ps)
            solid, faint = [p for p in parts if p[1] >= 0.9], [p for p in parts if 0 < p[1] < 0.9]
            if not solid and not faint:
                raise ValueError("nothing drawn")
            if not solid and not ours.startswith("wifi"):  # faint as a whole: draw it in full
                solid, faint = faint, []
            icon = [join(solid)] + ([join(faint)] if faint else [])
            out[MDI[key]] = icon if len(icon) > 1 else icon[0]
        except ValueError as err:
            problems.append(f"{line}: {err}")
    draw = lambda name: "".join(("M0 0" if p[0][0] == "m" else "") + p[0] for p in shapes(ET.parse(FILES[name]).getroot()))
    weather = {state: draw(name) for state, name in WEATHER.items()}
    # many icons share a drawing: list each once
    drawings = []
    numbers = {}
    for ours, icon in out.items():
        if icon not in drawings:
            drawings.append(icon)
        numbers[ours] = drawings.index(icon)
    (HERE.parent / "custom_components/adwaita/frontend/icons.js").write_text(
        "// Built by tools/icons.py from GNOME's adwaita-icon-theme and tools/devices. See ICONS-LICENSE.txt.\n"
        "// Home Assistant's drawing: GNOME's, or [GNOME's, its faint part]\n"
        f"const drawings = {json.dumps(drawings, separators=(',', ':'))};\n"
        f"export default new Map(Object.entries({json.dumps(numbers, separators=(',', ':'))}).map(([d, i]) => [d, drawings[i]]));\n"
        f"export const weather = {json.dumps(weather, separators=(',', ':'))};\n")
    print(len(out), "icons"); print(*problems, sep="\n")
