export const meta = {
  name: 'kolo-dve-nastaveni',
  description: 'Sedm lamacu hleda, jak se dvema koly f57v cte list f66r jako tentyz text pres dve nastaveni; co projde nulou, jde k overeni',
  phases: [
    { title: 'Lamani', detail: 'sedm rodin postupu nad spolecnym balikem dat, kazda s nulou a zasazenou kontrolou' },
    { title: 'Overeni', detail: 'nezavisle prepocitani a utok na to, co proslo' },
  ],
}

const SCR = '/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog'
const REPO = '/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich'

const COMMON = [
  "You are one of several crackers working in parallel on one small, hard puzzle from the Voynich manuscript. Work alone, in your own directory, and report honestly: a negative result with a working null is worth more than a pretty story. Write your report in English.",
  "",
  "THE OBJECT",
  "Folio f57v carries a wheel: four concentric written bands. From outside in:",
  "  ring1: 51 items, words and small groups of single signs ('marks');",
  "  row (ring 2): 17 single signs written four times around = 68 cells: o l d r v x k m f 169v t r? 170 171 y c 172 (the third and fourth time 'p' stands where 'f' stood);",
  "  ring3: 31 items, words and marks;",
  "  ring4: 35 items: mostly single signs (the signs of the row once, in another order), then five words.",
  "The owner of the project (RemoteFox) reads the drawing as TWO ROTATING WHEELS: the outer wheel = ring1 + row, the inner wheel = ring3 + ring4 (+ the centre). Axiom of the work: this is a cipher device; the only question is how it is operated.",
  "Folio f66r (the same sheet of parchment) is, in his reading, the paper where settings of the wheel are noted: a left column of 15 words, next to it a column of single signs (one per text line), then the text lines. Each column word owns one to three lines. His claim, to be taken as the working assumption: THE LINES THAT BELONG TO ONE COLUMN WORD ARE THE SAME TEXT READ THROUGH DIFFERENT SETTINGS; the sign before the line is (part of) the setting. For the first block the signs are y and o; his words: 'you literally have the paper where the settings of the wheel are noted and twice the same text read through two settings, once as yo and once as oy'. Two wheels rotate, so a setting can have two parts.",
  "In his own transcript of the first 13 lines the lines of a block have the same number of words (9/9, 9/9, 8/8, 8/8, 9/9, 9/7) and he lined the words up in columns.",
  "",
  "DATA (read it first)",
  SCR + "/pack.json :",
  "  row[68]: {index, place 0..16, quarter 0..3, sign, start, middle, end} (angles in degrees, clockwise, of the drawing as it stands);",
  "  ring1[51], ring3[31], ring4[35]: {index (the ring's own order from its start bar), text, kind word|mark, start, middle, end, quarter_by_row_angle, quarter_by_count, quarter_by_count_with_start_bar};",
  "  row_quarter_starts;",
  "  leaf_remotefox: 6 blocks of his transcript (first 13 lines): {column_word, lines: [{sign, columns: [[word, ...], ...], as_written}]}. The columns are HIS alignment; a column may hold two or three words; as_written keeps his uncertain readings {a/b};",
  "  leaf_project: all 15 blocks / 32 lines as the project reads the leaf: {column_word, lines: [{sign, locus, words}]}. Word breaks differ in places from his transcript and the project gives block ykeol three lines (x, air, d) and block saly the signs sh, y; where both exist, prefer his transcript, and say which you used.",
  "Text is in EVA. Tokenise glyphs with the regex  c[ktpf]h|ch|sh|i+|.  (so ckh cth cph cfh, ch, sh and a run of i are single glyphs); 169v, 170, 171, 172, 195 and r? are single rare signs.",
  "Scans: " + REPO + "/data/scans/f57v.jpg (centre of the wheel at x=1728, y=1459) and " + REPO + "/data/scans/f66r.jpg. Pictures of the wheel with the project's readings laid over the scan: " + REPO + "/images/teorie/f57v_dve_kola.jpg (the two wheels tinted), " + REPO + "/images/teorie/f57v_o_pod_y.jpg (inner wheel turned as RemoteFox set it), " + REPO + "/images/teorie/f66r_sken_s_prepisem.jpg (the leaf with its transcription).",
  "",
  "WHAT IS KNOWN",
  "- Words of this text are built to one pattern: optional start (qo, o, d, y, s) + [bench ch/sh] + [gallows k t p f] + [bench] + run of e + ending (y, dy, aiin, ain, ar, al, ol, or, am, s, l, r, o, d ...). Variants that carry nothing: k~t, p~f, ch~sh, ain~aiin. The first line of a paragraph has p/f where other lines have k/t and often a decorative first sign (lines f66r.50 and f66r.63 are such lines). The start of a word follows the last sign of the word before it in the same line (after -y the next word tends to start qo-, after -n -l -r with o-); the first word of a line often has an extra first sign (y, d, s).",
  "- ESTABLISHED: line f66r.50 (sign y) follows the start of ring3. ring3 = daiin otey ofchey shes [o d] okeeod [l o] lkeeol dkedar ... ; line = pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals (daiin>pdaiin, otey>oteedy, ofchey>opchedy, shes>ypches, okeeod>okedals; a ring with its words dealt anew gives a run as good in 0 of 200). Line f66r.63 (sign y, also the first line of a paragraph) follows the END of ring3 (daiin>sholfordaiin, otal>otalor, daro>dar, daiin>odair). So with sign y a line carries a stretch of ring3, and the two stretches lie on the two sides of the start bar. No other line does, by plain likeness. The same opening also resembles ring1 at another place (daiir otey dshdy dkals at 104-142 degrees).",
  "- WARNING 1: the vocabulary of the wheel and of the leaf is extremely self-similar (daiin saiin daiir opaiin; kedar dkedar rkedam; okal qokal okedy qokeedy). Likeness of two words or of two sequences proves nothing by itself. An hour ago I believed rings 1 and 3 were parallel texts at one turn of the inner wheel (daiin under saiin, dkedar under rkedam, otal under shkeal, 'o d' under 'o d'); a ring with its words dealt anew gave as good a match in 343 to 362 of 400 deals. Every claim needs a null of this kind.",
  "- WARNING 2: on every page of the manuscript words at the same position of two lines are slightly more alike than after shuffling, and f66r is not special in this. Column likeness is not evidence either.",
  "- Tried on this wheel WITHOUT result, do not repeat in the same form: (a) the sign before the line as ONE setting of the disc for the whole line, every sign of the line that stands alone on ring4 replaced by the row sign over it or the other way round: 144 variants (3 index marks x 4 quarters x 2 directions x 2 forms x 3 ways to choose among equal signs), judged by the index of coincidence of the pooled output against signs dealt anew: nothing, although a planted cipher of that kind was found in 121 of 144; (b) Alberti's second method on ring4 alone, sign by sign, after every word its last sign under 'o' of the row: nothing, and ambiguous because l stands 5 times and y 3 times on ring4; (c) the row of 17 as a plain alphabet of the text: half of the signs of the text are not on the sign rings at all (e, i, n, ch, sh, q, a), and 7 of the 17 row signs are almost never written in the text; (d) whole words of a line as items of the wheel under the sign of that line: chance.",
  "- What the statistics of the whole book ask of such a device (hints, not law): a written word = front piece (all before e) + number of e (0, 1, 2) + back piece (all after e); about 17 common front pieces and 15 to 17 common back pieces; the pieces are chosen together, not on two discs turned separately; the start of the word carries no message; nothing set per line changes word statistics; one link of state: the end of the word just written governs the start of the next.",
  "- Bucket view (RemoteFox, today): 'I do not know whether the angles matter. Try splitting it into buckets, assume every quarter has the same number of items. Is aiin one sign or four? Just try things.' Counts: row 17 per quarter; ring1 51 = 4*13-1, ring3 31 = 4*8-1, ring4 35 = 4*9-1 (each one short of a multiple of four; with the start bar as a cell 13, 8 and 9 per quarter; 17, 13, 9, 8 are pairwise coprime; note that the count of ring1 depends on how its marks are joined). By the angle of the row quarters the rings fall 16/11/12/12, 10/7/7/7 and 12/11/6/6. In ring4 cut 9/9/9/8 the quarters are 'o v l r m aiin d 170 c | f s y l k x l r 171 | ar o r? y t l s d y | dar teodar otodal sheky oteeody x s l', and cell by cell the last quarter holds the sign of the quarter before it inside a word: ar>dar, o>teodar, y>sheky, t>oteeody, s>s. In ring3 cut 8/8/8/7 one column reads o, aros, vo, otal. These are looks of the last hour, not tested.",
  "- Angles: the inner wheel turned by T degrees clockwise puts an inner item with middle m under the outer place m+T. T=89.0 puts the first o of ring4 under the y of the first quarter of the row; this is how RemoteFox set it by hand: he found a word of the line on ring3 without its added start (pdaiin as daiin), took the row sign over it, and got x. T=350.3 puts the first o of ring4 under the last y of the row. T=156.2 puts the third y of ring4 under the first o of the row and ring3's 'daiin otey' under ring1's 'daiir otey'. Near T=22 y stands over o and o over y at once. As drawn (T=0) l, r, y and d of ring4 stand under the same sign of the row.",
  "",
  "PROTOCOL (mandatory)",
  "1. A procedure must be mechanical: something a scribe does with the two wheels and the line (turn to this, find this, read that, write). State it in numbered steps with every parameter fixed.",
  "2. Design on the blocks 'rary' and 'qor' (and on the wheel itself) only. Then run the frozen procedure on the other blocks of the transcript ('sals', 'dary', 'ykeol', 'saly') and on the blocks of leaf_project that are not in the transcript. Report both.",
  "3. Measure with a number that would be high if the claim were true. For 'same text through two settings': decode both lines of a block with their own settings and count the agreeing units column by column; or map line 1 to line 2 and count hits.",
  "4. Nulls, at least 500 draws each; report the share of draws that score at least as high as the real leaf: (a) the words of the second line shuffled among the columns; (b) the signs dealt anew among the lines; (c) where the wheel is used, the items of the ring dealt anew among its places (words among word places, marks among mark places).",
  "5. Count every variant you tried and correct for it (share times number of variants, or the best-of-variants distribution under the null).",
  "6. Planted control: write a synthetic leaf by a procedure of your own family on the real wheel (same line lengths, with 10 to 20 percent of errors) and show that your search finds it. If it cannot, say so: your negative result is then weak.",
  "7. hit = true only if on the HELD-OUT blocks the corrected null share is at most 0.01 and the planted control is found. Otherwise hit = false, however good it looks.",
  "Environment: Raspberry Pi 5, four cores, other crackers run at the same time. One process, no multiprocessing, keep any single run under ten minutes. Python: 'cd " + REPO + "/data && PYTHONPATH=../scripts uv run --project .. python <your script>' (project helpers such as f57v_virtual_wheel are importable; add '--with quickjs --with cairosvg' if you import f57v_turntable or draw), or plain python3 with only the pack. Write ONLY inside " + SCR + "/<your key>/ ; do not change anything in the repository, do not commit, do not use the network, do not start other agents.",
  "Finish with the structured report. In 'examples' walk the best procedure through two columns of block rary in plain words, step by step, so that a reader with the wheel in front of him can repeat it.",
  "",
].join("\n")

const FAMILIES = [
  {
    key: 'otoceni',
    task: "YOUR FAMILY (key 'otoceni'): substitution through the two sign rings. The row (outer wheel) and ring4 (inner wheel) as two alphabets, the setting as their relative position. For a block with signs a and b: the settings 'a over b' and 'b over a', with every reading of that (which wheel carries which sign, which of several equal signs, the nearest, the first from the start bar, one per quarter), by angle and by bucket (ring4 as 35 cells against 68; as 4x9 against 4x17; its first 17 cells against the 17 places of the row; aiin, ar, dar as one sign or several; the five words as cells). Units: every single sign of a word; then only the first sign after the start and the last sign; then only the gallows. State: none; the last sign of the word before; one step per word. Test the claim 'both lines of a block decode to the same thing' and the weaker one 'line 2 is line 1 pushed by the difference of the two settings'.",
  },
  {
    key: 'zdroj',
    task: "YOUR FAMILY (key 'zdroj'): ring3 (and ring1) as the text itself. Since the lines with sign y copy stretches of ring3, test this: every line of a block is a stretch of a text ring read from a place fixed by its sign (by angle, or by bucket and quarter; clockwise or anticlockwise; the two wheels alternately; windows of one quarter = 17 row places = 8 or 9 cells of ring3), and what differs from the ring is a transformation fixed by the sign. Learn the transformations ring3 > line f66r.50 and ring3 > line f66r.51 (the same nine cells? ring3's first nine cells with a mark pair counted as one cell are daiin otey ofchey shes [o d] okeeod [l o] lkeeol dkedar; line 51 is sair shekey qokeedar okal okedy qokeedy qokal okedy qokshd), freeze them, predict line f66r.63 and the lines of block 'fary' (the same signs y, o), and search the other lines for the stretch that the frozen transformation of their signs would need. Say plainly whether line 51 is or is not a rendering of the same nine cells as line 50.",
  },
  {
    key: 'kusy',
    task: "YOUR FAMILY (key 'kusy'): pieces of words on discs. Cut every word into start / gallows / bench-and-e group / ending, and also into front piece + number of e + back piece. For every block take the column pairs (word of line 1, word of line 2) and ask: is the change of a piece a fixed shift along some order of the pieces, the shift given by the two signs (their distance on the row, on ring4, in buckets)? Learn the order from 'rary' and 'qor', test it on the rest. Also answer three plain questions with counts and nulls: is the gallows of the second line fixed (in block rary line 2 has k in every word but the first); are the starts of the words given by the seam inside each line (in line 51 qo follows -y four times of four and o follows -r/-l three times of three); and once start and gallows are set aside, what is left that differs between the two lines, and is THAT a consistent substitution?",
  },
  {
    key: 'pary',
    task: "YOUR FAMILY (key 'pary'): the mark groups as written settings or as rewrite rules. Between its words ring1 has the groups v | vs ar | o d | l m | f o | sh | s y | a r | v r | d o l | o k, and ring3 has o d | l o | yf | s y | k | x | vo | sh | 172 | v. The leaf has one to three signs per column word. Test: (a) a group names a position of the two wheels (inner sign under outer sign, by angle and by bucket) and the words that follow it on the ring are what the device gives at that position: do those words relate to their position the way the lines of the leaf relate to theirs?; (b) a group is a rewrite pair (write x for y), applied between the two lines of a block; (c) the column word is made from the signs: seven of the fifteen are consonant + al/ar/ol + consonant with exactly two signs (sals from s, sh; saly; rary from y, o; fary from y, o; dary from f, 169; doly from x, t; salf from f, f). Find the rule that makes the column word from its signs through the wheel and test it on the other eight column words.",
  },
  {
    key: 'baleni',
    task: "YOUR FAMILY (key 'baleni'): packing. The message is a string of single signs of the row; a written word carries one or two of them and the rest is packing chosen by quarter or by state. Evidence on the rings to test first: 'o d' stands before okeeod and 'l o' before lkeeol; in ring4 the words of the last quarter hold the sign that stands in the same cell of the quarter before (ar>dar, o>teodar, y>sheky, t>oteeody). Find which part of a word carries the sign (the first sign after the start, the gallows, the last sign, ...) such that the two lines of a block carry the same string after a shift of the alphabet fixed by their signs (the order of the row, the order of ring4). Then: does the string carried by line f66r.50 equal the marks and first signs of the ring3 stretch it copies?",
  },
  {
    key: 'tabulka',
    task: "YOUR FAMILY (key 'tabulka'): the wheel as a table of buckets. Take RemoteFox's hint literally: every ring cut into four quarters with the same number of cells (row 4x17, ring1 4x13, ring3 4x8, ring4 4x9, with or without the start bar as a cell; and by the angle of the row for comparison). Build the tables and look, cell by cell, across the quarters of one ring and across the rings (what stands in the same cell of the four quarters; which row places lie over a cell); test what you see against rings with their items dealt anew. Then use the table as a device: quarter = setting (the four copies of the alphabet), cell = unit; the sign before a line picks the quarter or the cell; read the lines of a block through it. Also try stepping: each ring moved by one cell per word with its own period.",
  },
  {
    key: 'uzivatel',
    task: "YOUR FAMILY (key 'uzivatel'): free hand. You are the scribe at the desk with the two parchment wheels pinned at the centre and the leaf beside you. Look at the scans yourself (crop and enlarge: the start bars at about 300 to 310 degrees; the sign v near the start of rings 1, 3 and 4; the four figures in the centre with inscriptions that point across; the numbered signs 169 to 172 that the book never writes as letters, compare the four numbers on Alberti's fixed disc; the curia disc of the 16th century wrote the number of the setting before the text and changed it every three or four words). Propose at least eight literal ways of working for block rary (signs y and o, column word rary) and try each by hand and by script on its two lines; keep what survives the nulls on the held-out blocks. Do not optimise a statistic: look for a way of working that a man can follow in five steps and that makes line f66r.51 out of line f66r.50, or both out of the stretch of ring3 that line 50 copies.",
  },
]

const REPORT = {
  type: 'object',
  properties: {
    family: { type: 'string' },
    which_reading_used: { type: 'string', description: 'transcript of RemoteFox, project reading, or both, and for which lines' },
    variants_tried: { type: 'integer' },
    best_procedure: { type: 'string', description: 'numbered mechanical steps with every parameter fixed' },
    design_score: { type: 'string' },
    heldout_score: { type: 'string' },
    heldout_null_share: { type: 'number', description: 'share of null draws scoring at least as high on the held-out blocks, before correction' },
    corrected_null_share: { type: 'number' },
    planted_control_found: { type: 'boolean' },
    hit: { type: 'boolean' },
    examples: { type: 'string' },
    dead_ends: { type: 'array', items: { type: 'string' } },
    observations: { type: 'array', items: { type: 'string' }, description: 'things seen in the data that someone else should test, each with the count behind it' },
    files: { type: 'array', items: { type: 'string' } },
  },
  required: ['family', 'which_reading_used', 'variants_tried', 'best_procedure', 'design_score', 'heldout_score', 'heldout_null_share', 'corrected_null_share', 'planted_control_found', 'hit', 'examples', 'dead_ends', 'observations', 'files'],
}

const VERDICT = {
  type: 'object',
  properties: {
    family: { type: 'string' },
    confirmed: { type: 'boolean' },
    recomputed_heldout_score: { type: 'string' },
    recomputed_null_share: { type: 'number' },
    problems: { type: 'array', items: { type: 'string' } },
    what_survives: { type: 'string' },
    files: { type: 'array', items: { type: 'string' } },
  },
  required: ['family', 'confirmed', 'recomputed_heldout_score', 'recomputed_null_share', 'problems', 'what_survives', 'files'],
}

phase('Lamani')
const reports = (await parallel(FAMILIES.map(family => () =>
  agent(COMMON + family.task, { label: 'lamac:' + family.key, phase: 'Lamani', schema: REPORT })
    .then(report => report && ({ ...report, key: family.key }))
))).filter(Boolean)
log(reports.length + ' z ' + FAMILIES.length + ' lamacu odevzdalo; hit hlasi: ' + (reports.filter(report => report.hit).map(report => report.key).join(', ') || 'nikdo'))

const candidates = reports
  .filter(report => report.hit || report.corrected_null_share <= 0.05 || report.heldout_null_share <= 0.02)
  .sort((one, other) => one.corrected_null_share - other.corrected_null_share)
const chosen = candidates.slice(0, 3)
if (candidates.length > chosen.length) {
  log('k overeni jdou jen tri nejlepsi; vynechano: ' + candidates.slice(3).map(report => report.key).join(', '))
}

phase('Overeni')
const verdicts = (await parallel(chosen.map(report => () =>
  agent([
    "You are an adversarial checker. A cracker claims a way of using the wheel of f57v to read the leaf f66r. Your job is to REFUTE it; if in doubt, it is not confirmed. Write in English.",
    "",
    "Background, data and protocol the cracker was given:",
    COMMON,
    "THE CLAIM (family '" + report.key + "')",
    "Procedure: " + report.best_procedure,
    "Reading used: " + report.which_reading_used,
    "Design score: " + report.design_score,
    "Held-out score: " + report.heldout_score,
    "Held-out null share: " + report.heldout_null_share + ", corrected: " + report.corrected_null_share + ", variants tried: " + report.variants_tried,
    "Examples: " + report.examples,
    "Files of the cracker: " + report.files.join(', '),
    "",
    "DO THIS",
    "1. Re-implement the procedure from its text alone, in your own script in " + SCR + "/overeni_" + report.key + "/ , without reading the cracker's code first. If the text is not enough to implement it, that is a problem in itself: list what was missing, then read the code.",
    "2. Recompute the held-out score and the three nulls of the protocol (at least 1000 draws).",
    "3. Attack: was anything about the held-out blocks used in the design (parameters, cuts, choice among variants)? Does the score come from the self-similar vocabulary or from the seam rather than from the wheel (replace the wheel by one with its items dealt anew; replace the leaf by line pairs taken from other pages if you can read them from " + REPO + "/data/ZL3b-n.txt, or by lines of f66r from different blocks)? Is the count of variants honest? Does the planted control really resemble the claim?",
    "4. Say what, if anything, survives, in one paragraph a reader can act on.",
  ].join("\n"), { label: 'overeni:' + report.key, phase: 'Overeni', schema: VERDICT })
))).filter(Boolean)

return { reports, verdicts }
