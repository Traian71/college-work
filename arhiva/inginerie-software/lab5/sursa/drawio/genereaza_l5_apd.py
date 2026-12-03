# L5 IS (Moodle): "Proiectati diagramele de secventa si colaborare pentru algoritmii din L5 APD1 - sortarea paralela."
# Genereaza 4 diagrame .drawio (secventa + colaborare pentru QuickSortPar si MergeSortPar) si linkurile #R pentru app.diagrams.net.
import base64, urllib.parse, zlib
from xml.sax.saxutils import escape


def model(cells, W, H):
    return (f'<mxfile><diagram name="Pagina-1"><mxGraphModel dx="1000" dy="800" grid="1" gridSize="10" page="1" pageScale="1" '
            f'pageWidth="{W}" pageHeight="{H}"><root><mxCell id="0"/><mxCell id="1" parent="0"/>{"".join(cells)}</root></mxGraphModel></diagram></mxfile>')


def esc(s):
    return escape(s, {'"': "&quot;"})


class D:
    def __init__(self):
        self.c, self.n = [], 0

    def id(self):
        self.n += 1
        return f"c{self.n}"

    def v(self, val, style, x, y, w, h):
        self.c.append(f'<mxCell id="{self.id()}" value="{esc(val)}" style="{style}" vertex="1" parent="1">'
                      f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')

    def e(self, val, x1, y1, x2, y2, style, puncte=(), off=-9):
        pts = ('<Array as="points">' + "".join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in puncte) + "</Array>") if puncte else ""
        self.c.append(f'<mxCell id="{self.id()}" value="{esc(val)}" style="{style}" edge="1" parent="1"><mxGeometry relative="1" as="geometry">'
                      f'<mxPoint x="{x1}" y="{y1}" as="sourcePoint"/><mxPoint x="{x2}" y="{y2}" as="targetPoint"/>{pts}'
                      f'<mxPoint y="{off}" as="offset"/></mxGeometry></mxCell>')


LIFE = ("shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;html=1;container=0;collapsible=0;"
        "recursiveResize=0;outlineConnect=0;size=40;fontSize=13;")
ACT = "html=1;points=[];perimeter=orthogonalPerimeter;outlineConnect=0;fillColor=#ffffff;"
CALL = "endArrow=block;endFill=1;html=1;fontSize=12;labelBackgroundColor=#ffffff;"
CREATE = "endArrow=open;endFill=0;dashed=1;html=1;fontSize=12;labelBackgroundColor=#ffffff;"
RET = "endArrow=open;endFill=0;dashed=1;html=1;fontSize=12;labelBackgroundColor=#ffffff;"
SELF = "endArrow=block;endFill=1;html=1;edgeStyle=none;rounded=0;"
TXT = "text;html=1;align=left;verticalAlign=middle;fontSize=12;"
FRAME = "shape=umlFrame;whiteSpace=wrap;html=1;width=46;height=24;fontStyle=1;fontSize=13;fillColor=none;"
SEP = "line;strokeWidth=1;dashed=1;html=1;strokeColor=#000000;"


def secventa(alg):
    """alg: dict cu textele mesajelor pentru QuickSortPar sau MergeSortPar"""
    d = D()
    P, L, R = 150, 620, 920
    W, H = 1240, 760 if alg["final"] else 700
    sf = H - 40
    d.v(f"p : Program", LIFE, P - 80, 20, 160, sf - 20)
    d.v("leftThread : Thread", LIFE, L - 80, 150, 160, sf - 150)
    d.v("rightThread : Thread", LIFE, R - 80, 210, 160, sf - 210)
    # perioade de activare
    d.v("", ACT, P - 6, 100, 12, sf - 130)
    d.v("", ACT, L - 6, 290, 12, 250)
    d.v("", ACT, R - 6, 320, 12, 300)

    def self_msg(x, y, text, h=22):
        d.e("", x + 6, y, x + 6, y + h, SELF, [(x + 46, y), (x + 46, y + h)])
        d.v(text, TXT, x + 52, y - 4, 420, 24)

    self_msg(P, 110, alg["m1"])
    d.e(alg["m2"], P + 6, 170, L - 80, 170, CREATE)
    d.e(alg["m3"], P + 6, 230, R - 80, 230, CREATE)
    d.e("4 : Start()", P + 6, 295, L - 6, 295, CALL)
    d.e("5 : Start()", P + 6, 325, R - 6, 325, CALL)
    # blocul par: cele doua threaduri sorteaza in acelasi timp
    d.v("par", FRAME, 400, 350, 820, 140)
    self_msg(L, 385, alg["m41"])
    d.v("", SEP, 400, 415, 820, 10)
    self_msg(R, 445, alg["m51"])
    d.e("6 : Join()", P + 6, 520, L - 6, 520, CALL)
    d.e("", L - 6, 540, P + 6, 540, RET)
    d.e("7 : Join()", P + 6, 590, R - 6, 590, CALL)
    d.e("", R - 6, 615, P + 6, 615, RET)
    if alg["final"]:
        self_msg(P, 650, alg["final"])
    return model(d.c, W, H)


def colaborare(alg):
    d = D()
    W, H = 1100, 520
    BOX = "rounded=0;whiteSpace=wrap;html=1;fontSize=13;fontStyle=4;"
    LINK = "endArrow=none;html=1;"
    ARR = "endArrow=block;endFill=1;html=1;"
    y = 250
    boxes = {"L": (60, "leftThread : Thread"), "P": (460, "p : Program"), "R": (860, "rightThread : Thread")}
    for k, (x, nume) in boxes.items():
        d.v(nume, BOX, x, y, 180, 50)
    # legaturile dintre obiecte
    d.e("", 460, y + 25, 240, y + 25, LINK)
    d.e("", 640, y + 25, 860, y + 25, LINK)
    # mesajele de pe legaturi, cu sageata spre obiectul care le primeste
    d.e("", 420, y + 5, 300, y + 5, ARR)
    d.v(alg["stanga"], "text;html=1;align=center;verticalAlign=bottom;fontSize=12;", 250, y - 105, 220, 105)
    d.e("", 680, y + 5, 800, y + 5, ARR)
    d.v(alg["dreapta"], "text;html=1;align=center;verticalAlign=bottom;fontSize=12;", 630, y - 105, 220, 105)
    # mesaje catre sine: p (sus), threadurile (jos)
    d.e("", 520, y, 580, y, SELF, [(520, y - 50), (580, y - 50)])
    d.v(alg["self_p"], "text;html=1;align=center;verticalAlign=bottom;fontSize=12;", 330, y - 170, 440, 115)
    for x, txt in ((150, alg["self_l"]), (950, alg["self_r"])):
        d.e("", x - 30, y + 50, x + 30, y + 50, SELF, [(x - 30, y + 100), (x + 30, y + 100)])
        d.v(txt, "text;html=1;align=center;verticalAlign=top;fontSize=12;", x - 150, y + 105, 300, 30)
    return model(d.c, W, H)


QS = dict(
    m1="[left &lt; right] 1 : pivotIndex := Partition(left, right)",
    m2="2 : leftThread := new Thread(() =&gt; QuickSort(left, pivotIndex − 1))",
    m3="3 : rightThread := new Thread(() =&gt; QuickSort(pivotIndex + 1, right))",
    m41="4.1 : QuickSort(left, pivotIndex − 1)",
    m51="5.1 : QuickSort(pivotIndex + 1, right)",
    final=None,
    stanga="2 : new Thread(...)<br>4 : Start()<br>6 : Join()",
    dreapta="3 : new Thread(...)<br>5 : Start()<br>7 : Join()",
    self_p="[left &lt; right] 1 : pivotIndex := Partition(left, right)",
    self_l="4.1 : QuickSort(left, pivotIndex − 1)",
    self_r="5.1 : QuickSort(pivotIndex + 1, right)",
)
MS = dict(
    m1="[l &lt; r] 1 : m := l + (r − l) / 2",
    m2="2 : leftThread := new Thread(() =&gt; MergeSort(l, m))",
    m3="3 : rightThread := new Thread(() =&gt; MergeSort(m + 1, r))",
    m41="4.1 : MergeSort(l, m)",
    m51="5.1 : MergeSort(m + 1, r)",
    final="8 : Merge(l, m, r)",
    stanga="2 : new Thread(...)<br>4 : Start()<br>6 : Join()",
    dreapta="3 : new Thread(...)<br>5 : Start()<br>7 : Join()",
    self_p="[l &lt; r] 1 : m := l + (r − l) / 2<br>8 : Merge(l, m, r)",
    self_l="4.1 : MergeSort(l, m)",
    self_r="5.1 : MergeSort(m + 1, r)",
)

for nume_f, xml in (("secventa_QuickSortPar.drawio", secventa(QS)), ("colaborare_QuickSortPar.drawio", colaborare(QS)),
                    ("secventa_MergeSortPar.drawio", secventa(MS)), ("colaborare_MergeSortPar.drawio", colaborare(MS))):
    open(nume_f, "w", encoding="utf-8").write(xml)
    c = zlib.compressobj(9, zlib.DEFLATED, -15)
    raw = c.compress(xml.encode("utf-8")) + c.flush()
    link = "https://app.diagrams.net/?ui=kennedy&dark=0#R" + urllib.parse.quote(base64.b64encode(raw).decode(), safe="")
    open(nume_f + ".link", "w").write(link)
    print(nume_f, len(link))
