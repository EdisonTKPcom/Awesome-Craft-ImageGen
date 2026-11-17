#!/usr/bin/env python3
"""Workshop-and-canvas pixel banner for Awesome Craft ImageGen. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["110", "111", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "V": ["101", "101", "101", "101", "010"],
    "Y": ["101", "101", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.sweep{animation:sweep 2.8s steps(4) infinite}
@keyframes sweep{0%,100%{opacity:.25}50%{opacity:1}}
</style>
"""


def glyph(ch, x, y, col="#e8e4dc"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


wall = ["#181410", "#1c1814", "#221c18", "#28221c", "#2e2820", "#342e24", "#3a3428"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
r(0, 28, W, 6, "#100c0a")
r(0, 28, W, 1, "#5a4a38")

title = "CRAFT IMAGEGEN"
tx, ty = 22, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8e4dc")

for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#e0b070", "#c8a070", "#8fbf90", "#7ea8b8"][i % 4]
    r(x, 8, 1, 1, col, cls)

r(2, 26, 96, 2, "#5a4a38")
r(2, 28, 96, 5, "#221810")
r(2, 28, 96, 1, "#7a6a50")

# Left: a canvas on a stand
r(8, 14, 14, 12, "#2a241c")
r(8, 14, 14, 1, "#e0b070")
r(10, 16, 10, 8, "#3a3228")
r(12, 18, 3, 3, "#e0b070", "glow")
r(16, 19, 2, 2, "#7ea8b8", "glow2")
r(13, 22, 4, 1, "#8fbf90", "led")
r(10, 26, 1, 1, "#4a3a28")
r(19, 26, 1, 1, "#4a3a28")

r(22, 20, 8, 1, "#6a5a48")

# Centre: a node graph
r(30, 14, 36, 12, "#1c1814")
r(30, 14, 36, 1, "#c8a070")
r(32, 16, 8, 4, "#2a241c")
r(34, 17, 4, 1, "#e0b070", "led")
r(42, 18, 4, 1, "#6a5a48")
r(46, 16, 8, 4, "#2a241c")
r(48, 17, 4, 1, "#7ea8b8", "led2")
r(56, 18, 4, 1, "#6a5a48")
r(60, 16, 4, 4, "#2a241c")
r(61, 17, 2, 2, "#8fbf90", "glow3")
r(36, 22, 8, 2, "#28221c")
r(38, 22, 4, 1, "#c8a070", "led3")
r(50, 22, 8, 2, "#28221c")
r(52, 22, 4, 1, "#7ea8b8", "sweep")

r(66, 20, 8, 1, "#6a5a48")

# Right: an upscale board
r(74, 13, 20, 13, "#1c1814")
r(74, 13, 20, 1, "#8fbf90")
r(76, 16, 7, 5, "#2a2018")
r(78, 17, 3, 3, "#e0b070", "glow")
r(85, 16, 7, 5, "#243028")
r(87, 17, 3, 3, "#8fbf90", "glow2")
r(76, 22, 16, 2, "#2a241c")
r(78, 22, 12, 1, "#7ea8b8", "led")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#d6c7a1">'
    f"&gt; models checked, licences vary"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-imagegen.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
