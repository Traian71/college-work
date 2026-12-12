# verifică formula Temei 3 (numerotare nouă) prin enumerarea tuturor stărilor blocurilor (blocurile sunt independente)
import itertools, random
# graful blocurilor: (nod1, nod2, nume)
arce = [("N1","N2","1"),("N1","N3","2"),("N2","N3","3"),("N2","N4","4"),("N3","N5","5"),("N4","N5","P"),("N4","N6","6"),("N5","N6","7")]
def legat(bune):
    v = {"N1"}; sch = True
    while sch:
        sch = False
        for a, b, n in arce:
            if n in bune and ((a in v) != (b in v)): v |= {a, b}; sch = True
    return "N6" in v
for _ in range(5):
    R = {n: random.uniform(0.5, 0.99) for _, _, n in arce}
    exact = 0.0
    for st in itertools.product([0, 1], repeat=len(arce)):
        pr = 1.0; bune = set()
        for (a, b, n), s in zip(arce, st):
            pr *= R[n] if s else 1 - R[n]
            if s: bune.add(n)
        if legat(bune): exact += pr
    R1,R2,R3,R4,R5,R6,R7,RP = (R[k] for k in "1234567P")
    PSP = (R3*(R1+R2-R1*R2)*(R4+R5-R4*R5) + (1-R3)*(R1*R4+R2*R5-R1*R2*R4*R5)) * (R6+R7-R6*R7)
    PSnP = R3*(R1+R2-R1*R2)*(R4*R6+R5*R7-R4*R5*R6*R7) + (1-R3)*(R1*R4*R6+R2*R5*R7-R1*R2*R4*R5*R6*R7)
    formula = RP*PSP + (1-RP)*PSnP
    print(f"exact={exact:.12f} formula={formula:.12f} dif={abs(exact-formula):.1e}")
