import sys, pymupdf
from PIL import Image, ImageDraw, ImageFont
S = sys.argv[1]; p = pymupdf.open("caf/Lucrarea 1/Tables MIL-STD-105e.pdf")[2]; W = p.get_text("words")
def w(t, f=lambda x: True): return [x for x in W if x[4] == t and f(x)]
col = {t: w(t, lambda x: x[1] < 125)[0] for t in ("0.15", "0.65", "2.5", "10")}
litere = {t: w(t, lambda x: x[0] < 110 and x[1] > 125)[0] for t in "JKLMN"}
for k, v in {**col, **litere}.items(): print(k, [round(a, 1) for a in v[:4]])
K = 3.0
x0, x1 = litere["L"][0]-14, w("15", lambda x: x[1] < 125 and x[0] > col["10"][0])[0][0]-6
hy0, hy1 = col["0.15"][1]-24, col["0.15"][3]+23
ry0, ry1 = litere["K"][1]-5, litere["M"][3]+5
def crop(a, b):
    pm = p.get_pixmap(matrix=pymupdf.Matrix(K, K), clip=pymupdf.Rect(x0, a, x1, b)); return Image.frombytes("RGB", (pm.width, pm.height), pm.samples)
A, B = crop(hy0, hy1), crop(ry0, ry1)
im = Image.new("RGB", (A.width, A.height+B.height+8), "white"); im.paste(A, (0, 0)); im.paste(B, (0, A.height+8)); d = ImageDraw.Draw(im, "RGBA")
cw = (col["0.65"][0]-col["0.15"][0])/4  # 0,15 0,25 0,40 0,65... pasul coloanelor
cx = {k: (v[0]+v[2])/2 for k, v in col.items()}
pas = w("0.25", lambda x: x[1] < 125)[0]; pas = (pas[0]+pas[2])/2-cx["0.15"]
def cel(c, l, culoare):
    y0 = litere[l][1]-2.2; y1 = litere[l][3]+2.2
    d.rectangle([(cx[c]-pas/2+.5-x0)*K, (y0-ry0)*K+A.height+8, (cx[c]+pas/2-.5-x0)*K, (y1-ry0)*K+A.height+8], outline=culoare+(255,), width=5, fill=culoare+(28,))
V, R = (40, 140, 80), (205, 60, 40)
cel("0.65", "L", V); cel("2.5", "L", V); cel("0.15", "L", R); cel("10", "L", R); cel("0.15", "M", V); cel("10", "K", V)
im.save(S+"/tabel-sageti.png"); print(im.size, "pas", pas)
