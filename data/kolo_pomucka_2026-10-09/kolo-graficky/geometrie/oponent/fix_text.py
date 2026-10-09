"""
One-off: wording fixes in the opponent's own oponentura.md (gender of the seeker, script range, two numbers).
"""
from pathlib import Path

path = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/crack2/geometrie/oponent/oponentura.md")
text = path.read_text(encoding="utf-8")
changes = [
    ("(`o01` až `o21` v téhle složce); jeho výpisy jsem neopisovala. Do repozitáře ani do jeho složky jsem nezapsala nic.", "(`o01` až `o24` v téhle složce); výpisy hledající jsem neopisovala. Do repozitáře ani do její složky jsem nezapsala nic."),
    ("Obojí je vidět na `p03_wheel_gutter_*.jpg`", "Je to vidět na `p03_wheel_gutter_*.jpg`"),
    ("- **Polohy 15 slov a 34 znaků odečetl dobře** (moje a jeho se liší nejvýš o 15 bodů;", "- **Polohy 15 slov a 34 znaků odečetla hledající dobře** (moje a její se liší nejvýš o 15 bodů;"),
    ("(kolo 279 až 2 639, text 330 až 2 600)", "(kolo zhruba 275 až 2 640, text 330 až 2 600)"),
    ("Dvojčata na zrcadlových místech 4 dvojice ze 6, stejně jako u něj.", "Dvojčata na zrcadlových místech 4 dvojice ze 6, stejně jako u ní."),
    ("`fary` je bez protějšku, `saiin` navíc. To přiznal.", "`fary` je bez protějšku, `saiin` navíc. To přiznala."),
    ("(střed u sedmého až devátého slova, od některého slova o půl slova jinde)", "(střed mezi sedmým a devátým slovem, od některého slova o půl slova jinde)"),
    ("(to má i on v `s3_run.txt`)", "(to má i ona v `s3_run.txt`)"),
    ("Podle jeho kroku 2 („dokud nit leží na položce, trvá odstavec“)", "Podle jejího kroku 2 („dokud nit leží na položce, trvá odstavec“)"),
    ("V jeho vlastním výpisu `s6_run.txt` dá pět z pěti i první prstenec, když se nit vede na sloupec slov; zkoušel tři prstence", "V jejím vlastním výpisu `s6_run.txt` dá pět z pěti i první prstenec, když se nit vede na sloupec slov; zkoušela tři prstence"),
    ("Protože zkoušel tři prstence, patří k tomu i tahle cena", "Protože zkoušela tři prstence, patří k tomu i tahle cena"),
    ("(6 z 32, s posunutými nitěmi 0 až 7) zkusil sám;", "(6 z 32, s posunutými nitěmi 0 až 7) zkusila sama;"),
    ("Jeho tři vzory byly vybrané po pohledu", "Její tři vzory byly vybrané po pohledu"),
    ("první prstenec střídá slova a dvojice značek, takže je místně souměrný kolem každé druhé dvojice značek. Dvě z těch deseti míst jsou osy horní a dolní čtvrtiny.", "první prstenec střídá slova a skupiny značek, takže je místně souměrný kolem pěti z jedenácti skupin značek a na pěti dalších místech. Dvě z těch deseti míst jsou osy horní a dolní čtvrtiny."),
    ("ale zrcadlo té čtvrtiny klade on sám o 14° jinam.", "ale zrcadlo té čtvrtiny klade ona sama o 14° jinam."),
    ("Dvojznakové značky prvního prstence stojí nahoře i dole pod `x k` řady a pod 170 (dole o místo dál).", "Dvojice značek prvního prstence stojí před osou nahoře i dole pod `x k` řady, za osou nahoře pod dvanáctým místem a dole o místo dál (pod 170 a 171)."),
    ("Tah řady je podle jeho vlastních čísel přesně paprsek", "Tah řady je podle jejích vlastních čísel přesně paprsek"),
    ("- Postup neříká, co se se znakem dělá. To přiznal.", "- Postup neříká, co se se znakem dělá. To přiznala."),
    ("- **Ruce odečetl dobře** (moje polohy se liší nejvýš o 4°)", "- **Ruce odečetla dobře** (moje polohy se liší nejvýš o 4°)"),
    ("- Předěly odstavců listu leží u mezer třetího prstence čtvrtiny obrácené k listu (4 až 5 z 5); odstavec pod", "- Předěly odstavců listu leží u mezer třetího prstence čtvrtiny obrácené k listu (4 až 5 z 5) a 24 řádků z 34 leží nití na položce svého odstavce; odstavec pod"),
    ("`o20_k7_breaks.py` (`o20_run.txt`), `o21_fig_k7.py`, `o22_limits.py` (`o22_run.txt`, meze K6 a K7 od hrany k hraně stránek).", "`o20_k7_breaks.py` (`o20_run.txt`), `o21_fig_k7.py`, `o22_limits.py` (`o22_run.txt`, meze K6 a K7 od hrany k hraně stránek), `o23_k7_lines.py` (`o23_run.txt`, řádky na položce svého odstavce), `o24_k7_robust.py` (`o24_run.txt`, totéž při jiném složení archu a s nejlepším ze tří prstenců)."),
]
for old, new in changes:
    if text.count(old) != 1:
        raise ValueError(f"{text.count(old)} times: {old[:60]}")
    text = text.replace(old, new)
path.write_text(text, encoding="utf-8")
print("changed", len(changes))
