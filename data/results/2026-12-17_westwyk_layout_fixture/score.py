"""Score line wraps and an insertion against the Peterhouse manuscript fixture."""

import argparse
import pathlib
import urllib.request
import hashlib
import xml.etree.ElementTree as ET
import re, json, collections
SRC='https://services.cudl.lib.cam.ac.uk/v1/metadata/tei/MS-PETERHOUSE-00075-00001/'
HASH='d3e4fba654ab11314c777afb6cb33aae3c2b18744f1151dc04f82a2bbcc4eb83'

argp = argparse.ArgumentParser(description=__doc__)
argp.add_argument('--tei', type=pathlib.Path, help='use an already retrieved Cambridge TEI file')
args = argp.parse_args()
if args.tei:
    data = args.tei.read_bytes()
else:
    with urllib.request.urlopen(SRC, timeout=25) as response:
        data = response.read()
rf_sha = hashlib.sha256(data).hexdigest()
if rf_sha != HASH:
    raise SystemExit(f'Cambridge TEI fingerprint changed: {rf_sha}; recheck alignment before using it.')
# Manually registered after comparing the Cambridge images to the TEI.
# n is the number of completed space-separated editorial tokens;
# i is the number of letters on the earlier line if next token straddles.
EDGE={'14r':[(5,0),(10,0),(15,0),(19,0),(24,0),(28,0),(32,0),(36,0),(39,0),(44,0),(49,0)],
      '30v':[(3,0),(8,0),(11,4),(15,0)],
      '38v':[(3,0),(7,6),(10,0),(12,0),(18,0),(22,0),(26,0),(28,0),(30,7)],
      '62v':[(23,0)],'63v':[(3,0),(6,0),(9,0),(12,0),(14,0)]}
# ASCII descriptions stand for key-sign types; this is not a font.
KEY={'ring':'e','back_e':'q','hooked_stem':'u','vee':'a',
     'chevron':'c','two':'i','bee':'o','tailed_three':'n',
     'barred_oval':'r','cup':'t','nine':'g','capR':'d',
     'hash':'m','seven':'k','turned6':'h','eight':'f','upright':'s'}
MANUAL={'30v:3-4':(('ring back_e hooked_stem vee','chevron two bee tailed_three'),'equacion'),
        '38v:2-3':(('barred_oval ring cup barred_oval bee nine','barred_oval vee capR bee barred_oval hooked_stem hash'),'retrogradorum'),
        '38v:9-10':(('seven bee hash vee hooked_stem tailed_three capR','two cup turned6'),'komaundith'),
        '38v:1_intact':(('ring back_e hooked_stem vee chevron two bee tailed_three',),'equacion'),
        '62v:caret':(('tailed_three vee cup',),'nat'),
        '62v:left':(('hash vee two upright cup',),'maist'),
        '62v:right':(('eight two tailed_three capR ring',),'finde')}
def read(s):
    return ''.join(KEY[g] for g in s.split())
split_glyphs={}
for locus,(seq,expected) in MANUAL.items():
    split_glyphs[locus]=tuple(map(read,seq))
    assert ''.join(split_glyphs[locus])==expected, (locus,split_glyphs[locus])
# Pressure test one visibly separate two-stroke candidate (38v end of line 9).
# It is NOT included among the letters. Score both readings.
WEAK_MARK='38v:9-10'
PLAIN_62V={'minuta','dierum','equacio'}
PAT=re.compile('[a-z]+')
fold=lambda s:s.translate(str.maketrans('vwj','uui'))
locs={}
clear=collections.defaultdict(set)
root=ET.fromstring(data)
ns={'x':'http://www.tei-c.org/ns/1.0'}
body=root.find('.//x:body',ns)
text_div=body.find('x:div',ns)
def pparts(el):
    # Unlike itertext(), this preserves the Cambridge boundaries for notes.
    s=el.text or ''
    for child in list(el):
        s+= ('\n' if child.tag.rsplit('}',1)[-1]=='lb' else pparts(child))
        s+=child.tail or ''
    return s
for el in text_div.iter():
    tag=el.tag.rsplit('}',1)[-1]
    if tag=='pb': folio=el.get('n')
    elif tag=='p':
        for line in pparts(el).splitlines():
            if '[in cipher]' not in line:
                clear[folio].update(re.findall(r'\b[a-z]+\b',line.lower()))
        s=' '.join(''.join(el.itertext()).split())
        if '[in cipher]' not in s: continue
        s=s.split('[in cipher]')[1].strip(' ◤')
        for marker in (' Radix',' si multiplicamus',' Si verum',' J. Somer'):
            s=s.split(marker)[0]
        locs[folio]=s.strip().split()
assert set(locs)==set(EDGE)
assert locs['62v'][2:5]==['maist','nat','finde']
assert read(MANUAL['62v:caret'][0][0])==locs['62v'][3]
def make_rows(tape, edges):
    rows=[]
    cur, off=0, 0
    for n, i in edges:
        tokens=tape[cur:n]
        if off:
            tokens=[tokens[0][off:]]+tokens[1:]
        if i:
            tokens=tokens+[tape[n][:i]]
        assert tokens
        rows.append(tokens)
        cur,off=n,i
    tokens=tape[cur:] if not off else [tape[cur][off:]]+tape[cur+1:]
    rows.append(tokens)
    return rows
live={f:make_rows(t,EDGE[f]) for f,t in locs.items()}
# The script reads the fragment on its own line. Positives use the independent
# manual stroke-ID read above; remaining test flanks rely on the TEI/line map.
for f,rows in live.items():
    for ix,(left,right) in enumerate(zip(rows,rows[1:]),1):
        lid=f'{f}:{ix}-{ix+1}'
        if lid in split_glyphs:
            assert split_glyphs[lid]==(left[-1],right[0])
assert split_glyphs['38v:1_intact'][0] in live['38v'][0]
base={f:[r.copy() for r in rows] for f,rows in live.items()}
base['62v'][0].pop(3)  # visible word lives over line, not in baseline
# Other notes contribute only intact in-line runs, not oracle re-joins.
# On 62v, do not treat known abbreviated ordinary Latin as ciphertext runs.
def prior(fol):
    return {fold(w) for f, rows in base.items() if f != fol
            for row in rows for w in row if PAT.fullmatch(w)
            and not(f=='62v' and w in PLAIN_62V)}
def seams(f):
    return [(f'{f}:{i}-{i+1}',left[-1],right[0],bool(off))
            for i,((_,off),left,right) in
            enumerate(zip(EDGE[f],base[f][:-1],base[f][1:]),1)]
# Modes choose one parse rather than count a permissive alternative as correct.
MODES=[
 ('body_only',False,'none'),('caret',True,'none'),
 ('append_raised_at_end',False,'none'),
 ('caret_plus_all_joins',True,'all'),
 ('caret_plus_other_folio_recurrence',True,'known'),
 ('caret_plus_other_folio_recurrence_and_weak_mark',True,'marked'),
 ('caret_plus_readable_same_book_vocabulary',True,'with_plain'),
 ('caret_plus_readable_same_book_vocabulary_and_weak_mark',True,'with_plain_marked'),
 ('editorial_oracle_bound',True,'gold')]
for name, insert, mode in MODES:
    cnt=collections.Counter(TP=0,FP=0,TN=0,FN=0)
    selected=[]; output={}
    for f, rows in base.items():
        head=rows[0].copy()
        if insert and f=='62v':
            head.insert(3,read(MANUAL['62v:caret'][0][0]))
        lset=prior(f)
        for (lid,x,y,actual), next_row in zip(seams(f),rows[1:]):
            recurring=fold(x+y) in lset
            plain_recurrence=[f2 for f2,terms in clear.items() if f2!=f and x+y in terms]
            select={'none':False,'all':True,'known':recurring,
                    'marked':recurring or lid==WEAK_MARK,'gold':actual,
                    'with_plain': bool(recurring or plain_recurrence),
                    'with_plain_marked': bool(recurring or plain_recurrence or lid==WEAK_MARK)}[mode]
            if mode=='with_plain' and plain_recurrence:
                print('ordinary support',lid,plain_recurrence,'truth',actual)
            cnt['TP' if select and actual else 'FP' if select else 'FN' if actual else 'TN']+=1
            if select:
                selected.append(lid)
                head[-1]+=next_row[0]
                head+=next_row[1:]
            else:
                head+=next_row
        if name=='append_raised_at_end' and f=='62v':
            head.append(read(MANUAL['62v:caret'][0][0]))
        output[f]=head
        expected=locs[f].copy()
        if name=='body_only' and f=='62v': expected.pop(3)
        if name=='append_raised_at_end' and f=='62v':
            assert collections.Counter(''.join(head))==collections.Counter(''.join(expected))
        else:
            assert ''.join(head)==''.join(expected)
    assert (cnt['TP']+cnt['FN'],cnt['FP']+cnt['TN'])==(3,27)
    if name=='editorial_oracle_bound': assert output==locs
    exact=output['62v'][2:5]==locs['62v'][2:5]
    compact=lambda x: ''.join(x).replace(' ','')
    print(json.dumps({'mode':name,'seams':dict(cnt),'selected':selected,
      'full_folios_exact':sum(output[x]==locs[x] for x in locs),
      'equacion_intact_tokens':sum(ts.count('equacion') for ts in output.values()),
      'condition_negation_in_correct_slot':exact,
      'f62v_ink_letters_dropped':len(compact(locs['62v']))-len(compact(output['62v'])),
      'positive_precision':(cnt['TP']/(cnt['TP']+cnt['FP'])
        if cnt['TP']+cnt['FP'] else None)}))
# All line breaks, including the real negatives, and prior-match left/right
# indicators without dumping substantial primary source text.
seam_strings=[(f,lid,x,y,truth) for f in EDGE for lid,x,y,truth in seams(f)]
assert len(seam_strings)==30
all_ng=[fold(x+y) for f,l,x,y,p in seam_strings if not p]
print('false_join_occurrences',len(all_ng),'types',len(set(all_ng)))
# Full source decoding can bury rare target failures under nine correct
# ordinary decisions per miss. Report confusions separately from exact word count.
