import corpus
par, line, inside = [], [], []
for p in corpus.paragraph_tokens():
    for number, l in enumerate(p):
        for index, t in enumerate(l):
            if t.written == "tchor":
                where = f"{t.page}.{t.locus}"
                (par if (number == 0 and index == 0 and t.opens) else line if index == 0 else inside).append(where)
print("tchor opens a paragraph:", par)
print("tchor opens another line:", line)
print("tchor inside a line:", inside)
