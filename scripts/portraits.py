"""Builds the 40x40 pixel portraits in assets/ from the source photos.

Usage: python scripts/portraits.py <photo-folder> <out-folder>
The face is cut from hairline to chin, so no background comes along;
hair, neck and shoulders are drawn as pixel art around it.
"""
import sys
from PIL import Image, ImageDraw

src, out = sys.argv[1], sys.argv[2]

def load(name, rotate=0):
    im = Image.open(f"{src}/{name}").convert("RGB")
    return im.rotate(rotate, expand=True) if rotate else im

PEOPLE = {
  # name: (file, rotate, face box hairline-to-chin, hair, style, shirt, bg)
  "pat":     ("2.webp",   0, (172,105,392,388), "#1b1516", "long",  "#1f2a4d", "#ffcf4a"),
  "efe":     ("6.png",  -90, (45,140,258,385),  "#4a3426", "messy", "#f2f2f2", "#5ec8f2"),
  "john":    ("7.png",    0, (0,90,162,348),    "#c2a171", "swept", "#2a2a2a", "#9be37a"),
  "fee":     ("8.png",    0, (27,100,255,405),  "#2a1d1a", "long",  "#222222", "#ff9fbf"),
  "dulce":   ("10.webp",  0, (462,422,602,594), "#151112", "bob",   "#1a1a1a", "#c7a6ff"),
  "jeremy":  ("10.webp",  0, (882,172,968,266), "#141010", "short", "#f4f1ea", "#ffb36b"),
  "lorenzo": ("10.webp",  0, (1055,288,1325,556),"#121014", "short", "#6f7f93", "#7fe0d0"),
}

N = 40                          # tile size
FW, FH = 24, 28                 # face size
FX, FY = (N-FW)//2, 7           # face position

def portrait(file, rot, box, hair, style, shirt, bg):
    face = load(file, rot).crop(box).resize((FW, FH), Image.LANCZOS)
    mask = Image.new("L", (FW, FH), 0)
    ImageDraw.Draw(mask).ellipse((0, -4, FW-1, FH-1), fill=255)
    t = Image.new("RGB", (N, N), bg)
    d = ImageDraw.Draw(t)
    cx = N//2
    # hair behind the head
    if style == "long":
        d.rounded_rectangle((FX-4, FY-5, FX+FW+3, N+4), radius=10, fill=hair)
    elif style == "bob":
        d.rounded_rectangle((FX-4, FY-5, FX+FW+3, FY+FH-2), radius=10, fill=hair)
    elif style == "messy":
        d.ellipse((FX-3, FY-7, FX+FW+2, FY+FH//2+4), fill=hair)
    elif style == "swept":
        d.ellipse((FX-2, FY-6, FX+FW+1, FY+FH//2+2), fill=hair)
        d.polygon([(FX+6, FY-5), (FX+FW+1, FY-7), (FX+FW, FY-1)], fill=hair)
    else:
        d.ellipse((FX-2, FY-5, FX+FW+1, FY+FH//2+2), fill=hair)
    # neck and shoulders
    skin = face.getpixel((FW//2, FH-5))
    d.rectangle((cx-4, FY+FH-4, cx+3, N-6), fill=skin)
    d.rounded_rectangle((3, N-8, N-4, N+8), radius=7, fill=shirt)
    if style == "long":
        d.rectangle((FX-4, N-8, FX+1, N), fill=hair); d.rectangle((FX+FW-2, N-8, FX+FW+3, N), fill=hair)
    t.paste(face, (FX, FY), mask)
    # frame the top of the face with hair so no background shows at the temples
    frame = Image.new("L", (FW, FH), 255)
    ImageDraw.Draw(frame).ellipse((-1, 1, FW, FH+10), fill=0)
    ImageDraw.Draw(frame).rectangle((0, FH//2, FW, FH), fill=0)
    t.paste(Image.new("RGB", (FW, FH), hair), (FX, FY), frame)
    return t

sheet = Image.new("RGB", (len(PEOPLE)*(N+2)*5, (N+2)*5), "white")
for i, (name, spec) in enumerate(PEOPLE.items()):
    p = portrait(*spec)
    p.save(f"{out}/p_{name}.png")
    sheet.paste(p.resize((N*5, N*5), Image.NEAREST), (i*(N+2)*5, 5))
if len(sys.argv) > 3:
    sheet.save(sys.argv[3])
