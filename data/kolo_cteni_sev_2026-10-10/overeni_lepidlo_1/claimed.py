"""
What the proposal 'lepidlo' says comes out, copied word for word from its fields 'reads' and 'unseen_reads',
and the wheel as the brief of this run gives it.
"""

from __future__ import annotations

RING1 = "[v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin"
RING3_FIRST = "daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety"
RING3_SECOND = "[x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]"
RING3 = RING3_FIRST + " " + RING3_SECOND
RING4 = "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]"

RING3_FIRST_ENTRIES = "[v] > aiin(d?) | n > tey | y > fchey | y > shes | [d] > keeod(o!) | [o] > lkeeol | l > kedar(d!) | [yf] > aros | [y] > chedaiin | [k] > eeety"
RING3_SECOND_ENTRIES = "[x] > eeodal(d?) | [vo] > tchor | [sh] > kedar(-o) | r > al(d!) | [172] > aiin(d?) | n > aiin(-d) | n > tal | l > aro"
RING1_ENTRIES = "[v] > aly(s?) | y > oeos(s!) | [ar] > kees | [d] > oefchees(s?) | [m] > os | s > key | y > efo(d!) | [o] > rkedam | [sh] > fol(o?) | l > ar(s!) | r > dal(d!) | l > ty(y!) | [y] > aiir | r > tey | y > shdy(d!) | y > kals(d!) | s > ty | y > pchchy(-o) | [r] > paiin | n > al | l > karody | [r] > keey | y > aram | m > kar(qo!) | r > kal | l > kal(o!) | [l] > shkeal | l > ydas | [k] > sher | r > aiin(s!)"
RING_COUNTS = {"ring 1": ((8, 8), (8, 19)), "ring 3": ((4, 6), (5, 8))}

LINES = {
    "f66r.50": "aiin teedy pchedy chap chefchy shddy pches(y!) cholpchd kedals(o!)",
    "f66r.51": "air(s^) shekey keedar kal kedy(o!) keedy kal kedy(o!) kshd",
    "f66r.52": "kshedy(y^) chady cthdy kees cheeo kcho(o!) y chekeey chedy chckhy",
    "f66r.53": "shdy tedy chdy chedy tedal chcpheor kady(y!) ar tey(qo!) kol(-qo) ar(-d)",
    "f66r.54": "keeody(qo^) keody keody kar sheky keeody kedy(o!) kodary(-qo)",
    "f66r.55": "keeody(y^) choekeey keody(o!) chekeody keey yky chctho rotaiin",
    "f66r.56": "sheol(d^) kaiin(o!) sheodaiin",
    "f66r.57": "tocpheey ol kchody keody kshy paiin(qo!) airykodas kyd",
    "f66r.58": "sholdaiir(d^) alky(d!) shky ky shekair choty ar keey shdy kol(y!)",
    "f66r.59": "o(q^) cheky shcthy alalshedy cheta r sheod shokaiir chckhhy ard",
    "f66r.60": "shor sheodal sholdy kchedy pchy(qo!) ty chedaiir chees kardy(-o)",
    "f66r.61": "kchey(qo^) kaiir cheky aly aiin al shedy chedy lkar l kedy(o!)",
    "f66r.62": "l(o^) cheeky aiir chky axor(-d) akar ih(-o) y aiin",
    "f66r.63": "pchof sholfordaiin tar(qo!) talor fchedyr(-o) chedy ar dair faram",
    "f66r.64": "alcheeeky(d^) sheol airody chekchy shed kesho(y!) l lor(-o) sheor cheal",
    "f66r.65": "or(d^) shedy kar(o!) shedy kcheody(-qo) chxar aly(d!) fchdar(-o) cheor aly ry",
    "f66r.66": "shor shckheody al shedy kor al shes",
    "f66r.67": "psheody cfhol shofol keody(o!) kaldy tarody(y!) shedy shedy air",
    "f66r.68": "air(s^) l aiin aiin al ol cheody air aly airal olarshy or",
    "f66r.69": "tosheo kaldy(qo!) ky(o!) l(o!) kcheeky ky ary kees(o!) ly",
    "f66r.70": "todeeey keody(-qo) chdy keody(-qo) shedy shekeefy chdy sheol shol kedy aly",
    "f66r.71": "aiir(s^) cheol kal sheody chcthedy al shol keody(qo!) chody kechody(-qo)",
    "f66r.72": "shedy(s^) teedy(o!) keeody(y!) sheocthy l(o!) ld(-o) lshedy chokeey chekey chey",
    "f66r.73": "sheeod(y^) teeod tol ky(qo!) chckhedy shey cheol(d!) cheky cheo or",
    "f66r.74": "daiin(y^) shedy tchedy(o!) teochey(o!) tolchedy(-qo) lsheody ky aiin tam",
    "f66r.75": "tcheo sheor teody lpchees l ar(-d) alkey tey(o!) ltsholy shecthy r l",
    "f66r.76": "aiin(d^) sheol cthedy(qo!) kedy lchey kaly shcthy tal tchdy(o!)",
    "f66r.77": "key(qo^) ar(-d) lkeol kal(qo!) cheoky kchdy(y!) chody sheody ky ldy",
    "f66r.78": "or(d^) aiin sheeol lshedy(-o) lchedy cheedy shekol alol lodaiin(-o)",
    "f66r.79": "sheol teey(o!) ldaiin kalchedy pchedy(-o) kody(-qo) tchedy cphedy",
    "f66r.80": "aiin(d^) shey teoly raiin sheedy shcthy lkeol kol(qo!) kar(d!)",
    "f66r.81": "lchey lkeedy chety shekaly shckhar",
    "f86v5.7": "aiin teedy(qo!) pchey por(qo!) tol kshdy pcheey(qo!) shdar fchcfhy(-o)",
}
LEAF_COUNTS = {"checked": 260, "fit": 198, "noted": 41, "missing": 21, "unknown": 2}
PAGE_COUNTS = {"f8r": (93, 121), "f78r": (169, 246), "f108v": (389, 525)}
BUILT_ON = ("f66r.51",)
