export const meta = {
  name: 'kolo-navod-prepocet',
  description: 'Nine agents recount the numbers of the eight reports of the run kolo-jako-navod with scripts of their own, look at every named place of the wheel, and extend each ledger of what fits and what does not; no verdicts',
  phases: [
    { title: 'Prepocet', detail: 'one agent per report of a regularity, two for the procedures of use' },
  ],
}

const REPO = '/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich'
const ROOT = '/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad'
const PACK = ROOT + '/isolog/pack.json'
const REPORTS = ROOT + '/navod_hlaseni'
const FIRST_FILES = ROOT + '/navod'
const SCRATCH = ROOT + '/navod_prepocet'

const FRAME = `THE FRAME. Leaf f57v of the Voynich manuscript carries a wheel with four rings of writing round four figures. Its owner in this project, RemoteFox, reads it as what it is drawn as: THE WRITTEN DESCRIPTION OF A CIPHER AID, a wheel a person of the 15th century turned by hand to encipher and to decipher, with its rules written on it. This is not a claim you are asked to test, weigh or doubt. It is the frame you work in, the way an engineer reads a wiring diagram knowing it is a wiring diagram and asks only how the thing works. Agents before you kept turning the frame back into a hypothesis and answering 'not shown'. Do not do that. Nobody needs a verdict.

READ FIRST, WHOLE, IN THIS ORDER.
 1. ${REPO}/remotefox_analyza_spojeni_dokumentu.md, chapter '## Zadání pro další model' (it ends at '## Kde to stojí'): what is sought, how to think, what not to do, in RemoteFox's own words.
 2. ${REPO}/remotefox_analyza_kola.md, whole, with its pictures. The straightened quarters ${REPO}/images/teorie/f57v_ctvrtina_1.jpg to f57v_ctvrtina_4.jpg show what stands on one ray; ${REPO}/images/teorie/f57v_ctvrtiny_podle_poctu.jpg shows the wheel on the scan with our reading. The section 'Značky a slovo jako příklad pravidla' is the model of a result: one regularity of the text written as a table, found on the wheel under one way of reading, with a count of where it fits and where it does not.
 3. On the working page, in the chapter '## Kolo je dešifrovací pomůcka: jak ji použít', the trials 11, 20, 21, 24, 25 and 26. Trial 26 is the run before yours with its numbers already counted twice; what it says is known and is not to be recounted or reported as new.

THE WHEEL AND THE LEAF, as the project reads them (EVA; marks, that is single signs between words, in square brackets; 169v 170 171 172 195 are signs that stand almost nowhere else; r? is read with doubt):
 ring 1, clockwise from its start bar: [v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin
 ring 2, the row, one of its four copies: o l d r v x k m f 169v t r? 170 171 y c 172 (the third and fourth copy write p where the first two write f)
 ring 3: daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]
 ring 4: [o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]
 outside the wheel over the start of ring 1: dairal. The centre: four figures and eight inscriptions (wheel page, 'Střed').
 leaf f66r, in the same sheet: a column of 15 words (rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral), a column of 34 single signs (y o s sh y d o f 169 x air d sh y f f y o d s f c 172 x t o 195 l r t o x p d) and a line of text next to nearly every sign (f66r.50 to f66r.81). Which signs belong to which word is being corrected by RemoteFox (salf has y and f, not f f); treat the grouping from saly down as open. Leaf f49v has a column of single signs before its lines too.
 Item by item with angles: ${PACK}. Scans: ${REPO}/data/scans/f57v.jpg (centre of the wheel at pixel 1728, 1459), ${REPO}/data/scans/f66r.jpg. The virtual wheel, rings and centre turning apart: ${REPO}/scripts/f57v_virtual_wheel.py (virtual.Wheel(reading.joined(turntable.ring_items())).standing(name) gives the items of a ring with their angles; names prstenec1, prstenec3, prstenec4, virtual.ROW). The book: ${REPO}/data/ZL3b-n.txt through the project modules in ${REPO}/scripts (label_pages.read(), corpus.paragraphs(...), word_parts.split(word) = start / core / ending, lines.GLYPHS). Line boxes on the scans: ${REPO}/data/line_boxes/*.json. The tables of measured facts with their codes: ${REPO}/docs/FAKTA.md.

WORKING RULES. Write only inside ${SCRATCH}/<your key>/ (make it): scripts, outputs, cut pictures. Change nothing in the repository, no commits, no network. Python is run from ${REPO}/data as: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <your script>. The machine is a Raspberry Pi 5 with other work running: no process pools, nothing that runs longer than about five minutes. Write your report in Czech, in the first person feminine, in the plain words of the project's pages: say what stands where; no coined terms.`

const PART = `YOUR PART: COUNT IT A SECOND TIME AND EXTEND THE LEDGER. An agent before you took one regularity of the text, looked for it on the wheel and formed hypotheses about how the aid is used. RemoteFox will read those hypotheses on the page with their numbers 'fits k of n'. Before that every number has to be counted twice, by two who did not see each other's script. You are the second. You are NOT asked whether a hypothesis is true, likely or shown. Do not rank, do not refute, do not write 'not shown'. You are asked three things only: (1) is each number what the report says; (2) does each named thing stand where the report says it stands; (3) what else fits and what else does not fit that the report does not list.

HOW.
 1. Read the report whole. List every countable claim: every 'k of n', every percentage, every 'X stands at Y', every 'dealt anew gives ...', in the table from the text, in 'fits', 'misfits', 'example', 'on the wheel' and in the scan observations.
 2. For each claim write YOUR OWN script from the project's modules WITHOUT opening the first agent's script, and count. Only after that open its script and its run output; where the two numbers differ, find why (another reading of an item, another set of words, another form of the corpus, a slip) and say which holds, or that both hold and under which definition.
 3. For each claim about the wheel or a leaf: look at the place in the project's reading, then cut the place out of the scan and look. Say what stands there.
 4. Where a count on dealt or shuffled material stands next to a find: say what the deal kept fixed and whether the places that were counted had been fixed before the look or picked after it. If it is cheap, add one deal that keeps more fixed (a mark stays a mark and a word a word; or the first and the last glyph stay). This is one more piece of information next to the find, never a verdict on it.
 5. Extend the ledger of every hypothesis on both sides with the same care: more places where it fits (another quarter, ring 4, the centre, leaf f66r, the column of f49v, another hand, another page with a circle of text) and more places where it does not. Always 'k of n' with the list.
 6. Run the procedure of every hypothesis by hand, literally as it is written, on two places the report did not use. Write what comes out and at which step the procedure does not say what to do.
 7. Say every hypothesis once more, as sharply as the recounted ledger allows: still as a hypothesis about how the aid is used.

ORDER OF WORK. First the claims named below under 'DO FIRST' (the procedures of use lean on them), then the headline 'k of n' of every hypothesis, then the rest. Aim to return within about ninety minutes; say which claims you did not reach.`

const RETURN = `WHAT TO RETURN. For every hypothesis of the report: its name; the checks (the claim, what the report says, what you counted, whether they agree, and why not if they do not); what more fits; what more does not fit; the procedure run by hand on two new places; the hypothesis said once more; the next cheapest look. Then the checks of the table from the text, the claims you did not reach, what you saw on the scan, and your files.`

const TARGETS = [
  {
    key: 'zacatek_radku',
    report: 'pravidelnost_zacatek_radku',
    first: `(a) words of the wheel with no written mark before them begin like the first word of a line (d, y, s, t, p) in 22 of 37, words after a written mark in 4 of 18; after the start bar or after a sign the book does not write with 6 of 6; the words of a ring dealt anew among its places give as much 272 times of 20 000. (b) the five signs the book puts before a line or a paragraph (d, k, f/p, t, y) stand at the odd places 3, 7, 9, 11, 15 of the row; the columns of single signs take from odd places 22 of 29 (f66r) and 14 of 17 (f49v). (c) on f66r the sign before a line goes forward along the row in 18 pairs of 24, from line 65 down 14 of 16. (d) on f49v a counter by six in the order of the row stands where the line's own sign would stand; lines of f49v begin with their own sign 4 of 23, lines of f66r 17 of 27.`,
  },
  {
    key: 'prvni_radek',
    report: 'pravidelnost_prvni_radek',
    first: `(a) the ladder from the middle of the quarter (ninth place): a label or a circle opens with o (59 and 74 %), a line with d or y (36 %), a paragraph with k or t (34 %) and with p or f (49 %). (b) f or p of a word of the wheel goes with the half of the row over it in 9 items of 9. (c) the rings are written in the dress of a first line of a paragraph (p, f before a bench 3 of 4; a bench with a plume 4 of 5). (d) three paragraphs of the book are ring 3 from its bar with p in front; with the inner disc turned 155.8 degrees its start bar stands under y of the group s y.`,
  },
  {
    key: 'konec_radku',
    report: 'pravidelnost_konec_radku',
    first: `(a) daram and rkedam of ring 1 end on the ray over kedar (tedar on the scan) and dkedar of ring 3, m outside and r inside; in the text -edar is last in a line 2 times of 136 and -edam 21 times of 29. (b) the closed form comes when the row has run out: on the lines of the two leaves with a sure sign in the margin 7 of 17 against 0 of 30. (c) the four words of ring 1 that stand at the seams of the row have the highest share 'last in a line'. (d) l, r, m at the even places 2, 4, 8; the marks l m side by side and after them a word from the edge of a line.`,
  },
  {
    key: 'vysoky_znak',
    report: 'pravidelnost_vysoky_znak',
    first: `(a) the free places of a tall sign lie on every band in two arcs (39 of 40) and the forced places are always k (11 of 11). (b) after l the wheel has k at once 4 times of 4. (c) in the words a leaf copies from the wheel, t or k stays as on the wheel in 5 words of 5 and f or p follows the stretch of the leaf in 3 of 3. (d) in the text the next free tall sign of a line repeats in 57 to 61 %; the reading tedar for kedar of ring 3.`,
  },
  {
    key: 'pocty',
    report: 'pravidelnost_pocty',
    first: `(a) ring 3 says the run 3 3 2 2 1 0 twice (12 words of 12, a bench counted as two arcs), the first run with k, the second with t; which readings it needs (tedar, lkeeol, eeety) and what stays of it with a bench not counted as two. (b) in the text a step of the count by one down is commoner than by one up in three hands (962 and 661, 1 134 and 846, 696 and 573), and after a word with no arc comes three or more. (c) two positions of the inner disc a quarter of the row apart (64.0 and 157.1 degrees): on the rays of the sign 171 another tall sign 4 of 4 at 64.0 and the same 3 of 3 at 157.1. (Already counted twice, leave it: words with two or three e stand in rings 1 and 3 only after marks.)`,
  },
  {
    key: 'stavba_slova',
    report: 'pravidelnost_stavba_slova',
    first: `(a) words with e stand after the start bar, words with a before it: with e 10 of 13 in the first quarter and 2 of 12 in the last, with a 2 of 13 and 11 of 12. (b) a sign at an odd place of the row does not close a word, a sign at an even place closes it: 8 written signs of 9; ring 4 has at least two other signs between two opening ones. (c) okeeod, lkeeol, dkedar, rkedam as one body with four edges, a walk o l d r along the first four places of the row.`,
  },
  {
    key: 'sev_zbytek',
    report: 'pravidelnost_sev_zbytek',
    first: `(a) with the seam table taken from the circular texts of the book the wheel fits in 9 groups of 9 and has o before a tall sign in 14 words of 14; qo stands on the wheel in 1 word of 22, as rarely as in the circles of the book. (b) the first words over a new copy of the row carry an extra sign (rkedam, dkals, qokar: 3 of 3). (c) a word after a word (no mark between) fits the seam no better than words dealt anew (15 of 30 against 14.6). (d) ring 4 read for the seam: 6 strong seams and 7 against.`,
  },
  {
    key: 'postupy_kraje',
    report: 'postupy',
    first: `You take PROCEDURES 1 AND 2 of the report (the gluer of edges; the row as a ruler of borders and a pointer of the line). (a) THE CLOSED END OF A LINE AGAINST THE SIGN IN THE MARGIN on f66r and f49v: the report says a line ends in a closed form (-m, -g, y after l or r, -ls) in 11 lines of 27 whose margin sign stands at the end of the row (y, c, 172) or at its middle (f/p), and in 0 lines of 31 with another sign. List every line of both leaves with its margin sign, the place of that sign in the row, its last word, and closed or open. Fix the definition of 'closed' BEFORE you count: once as the report has it, once from the project's records on the end of a line (FAKTA A28 to A33, docs/pozorovani/konec_radku_m.md). The pairing of signs and lines of f66r below line 66 is open (13 signs for 12 lines): count under the project's pairing and under every other pairing that the scan allows. Say which places were chosen after looking. (b) the same count by hand on the sign before each line of the text of the book where there is no column: do lines that begin with y, or with f/p, end closed more often. (c) run procedures 1 and 2 literally on f66r.52, f66r.53 and on the first two lines of f49v, word by word, and write what comes out.`,
  },
  {
    key: 'postupy_telo',
    report: 'postupy',
    first: `You take PROCEDURES 3 AND 4 of the report (the counter; the address and the two discs). (a) the lines of f66r said to tick: 51 (0 1 2, 0 1 2), 54 (2 1 1 0, 3 2 1 0), 67, 68 and the end of 70: write the count of arcs word by word for every line of the leaf, with a bench counted as two and with a bench not counted, and say how many lines of the leaf and of two other pages of the same hand tick the same way. (b) the position of the inner disc near 157 degrees (the start bar under y of the group s y of ring 1): read f66r.50 and f86v5.7 word by word along the rays and say for every word of the line which item of ring 1 and of ring 3 stands on its ray; then f43r.7 (pshesy otey kshdy opchdy kedar) and how many first lines of paragraphs of the book carry three or more items of rings 1 and 3 in a row. (c) the count 'a line carries a whole rarer item of the wheel within 12 degrees of a copy of its margin sign': 7 lines of 21 against 6.9. (d) run procedures 3 and 4 literally on f66r.52, f66r.53 and f86v5.7, word by word, and write what comes out.`,
  },
]

const RECOUNT = {
  type: 'object',
  properties: {
    hypotheses: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          checks: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                claim: { type: 'string' },
                said: { type: 'string' },
                counted: { type: 'string' },
                agrees: { type: 'boolean' },
                why_differs: { type: 'string' },
              },
              required: ['claim', 'said', 'counted', 'agrees'],
            },
          },
          more_fits: { type: 'string', description: 'k of n and the list.' },
          more_misfits: { type: 'string', description: 'k of n and the list.' },
          by_hand: { type: 'string', description: 'The procedure run literally on two new places, with what comes out and where it does not say what to do.' },
          said_again: { type: 'string', description: 'The hypothesis once more, as sharply as the recounted ledger allows.' },
          next_look: { type: 'string' },
        },
        required: ['name', 'checks', 'more_fits', 'more_misfits', 'by_hand', 'said_again', 'next_look'],
      },
    },
    table_checks: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          claim: { type: 'string' },
          said: { type: 'string' },
          counted: { type: 'string' },
          agrees: { type: 'boolean' },
          why_differs: { type: 'string' },
        },
        required: ['claim', 'said', 'counted', 'agrees'],
      },
    },
    not_reached: { type: 'array', items: { type: 'string' } },
    scan_observations: { type: 'array', items: { type: 'string' } },
    files: { type: 'array', items: { type: 'string' } },
  },
  required: ['hypotheses', 'table_checks', 'not_reached', 'files'],
}

phase('Prepocet')
const recounts = (await parallel(TARGETS.map(one => () =>
  agent(`${FRAME}

${PART}

THE REPORT YOU COUNT A SECOND TIME (key '${one.key}'): ${REPORTS}/${one.report}.txt (the same as data: ${REPORTS}/${one.report}.json). The files of the agent who wrote it: ${FIRST_FILES}/${one.report === 'postupy' ? 'postupy' : one.key}/ (do not open its scripts before you have your own numbers). Your own files go to ${SCRATCH}/${one.key}/.

DO FIRST: ${one.first}

${RETURN}`, { label: `prepocet:${one.key}`, phase: 'Prepocet', schema: RECOUNT })
    .then(recount => (recount ? { key: one.key, recount } : null))
))).filter(Boolean)
log(`${recounts.length} of ${TARGETS.length} agents returned a recount`)

return { recounts }
