export const meta = {
  name: 'kolo-jako-navod',
  description: 'Seven agents read f57v as the description of a cipher aid: each takes one measured regularity of the text, writes it as a table and looks for it on the wheel in every way of reading; one more puts their finds together into ways of using the aid',
  phases: [
    { title: 'Pravidelnosti', detail: 'seven agents, one regularity of the text each, hypotheses with what fits and what does not' },
    { title: 'Postupy', detail: 'one agent builds candidate procedures of use from the seven reports' },
  ],
}

const REPO = '/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich'
const PACK = '/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog/pack.json'
const SCRATCH = '/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/navod'

const FRAME = `THE FRAME. Leaf f57v of the Voynich manuscript carries a wheel with four rings of writing round four figures. Its owner in this project, RemoteFox, reads it as what it is drawn as: THE WRITTEN DESCRIPTION OF A CIPHER AID, a wheel a person of the 15th century turned by hand to encipher and to decipher, with its rules written on it. This is not a claim you are asked to test, weigh or doubt. It is the frame you work in, the way an engineer reads a wiring diagram knowing it is a wiring diagram and asks only how the thing works. Agents before you were asked the same and kept turning the frame back into a hypothesis and answering 'not shown'. Do not do that. Nobody needs another verdict. What is needed is somebody who LOOKS, sees what fits and what does not, and FORMS HYPOTHESES about how the aid is used, so that RemoteFox does not have to do it by hand for two months.

READ FIRST, WHOLE, IN THIS ORDER.
 1. ${REPO}/remotefox_analyza_spojeni_dokumentu.md, chapter '## Zadání pro další model' (it ends at '## Kde to stojí'). It is your brief in RemoteFox's own words: what is sought, how to think, what not to do, the method he wants, the suspicions on the table, the tools. Everything below only applies it.
 2. ${REPO}/remotefox_analyza_kola.md, whole, with its pictures. The straightened quarters ${REPO}/images/teorie/f57v_ctvrtina_1.jpg to f57v_ctvrtina_4.jpg show what stands on one ray; ${REPO}/images/teorie/f57v_ctvrtiny_podle_poctu.jpg shows the wheel on the scan with our reading. The section 'Značky a slovo jako příklad pravidla' is THE MODEL of a result: one regularity of the text (the seam) written as a table, found on the wheel under one way of reading (the last mark of a group is the end of what already stands; the word after it has the start the text gives after such an end), with a count of where it fits (12 groups of 14) and where it does not, and the other ways of reading tried next to it.
 3. On the working page the chapter '## Hra s písmenky' (rewrite rules of the leaf, geometry of the wheel, the crib sheet of the virtual wheel, where something fits) and, in the chapter '## Kolo je dešifrovací pomůcka: jak ji použít', the trials 11, 20, 21, 24 and 25.

THE METHOD (his): take a regularity of the text that is already measured; write it as a table 'what after what' or 'what where'; look for that table on the wheel. Try every way of reading the wheel: neighbours clockwise; every other item; along one ray across the rings; the opposite across the axis of a quarter; the same place in the next and in the opposite quarter; along a spoke of the centre outwards and inwards; backwards; and the wheel as two discs turned against each other (outer disc = ring 1 + the row of seventeen written four times; inner disc = ring 3 + ring 4 + the centre). A rule need not have a reason. A medieval person made this: expect an overcomplicated simple thing, 'from the first column and the third because I like primes', a finger that goes one to the right, a wheel turned by one place.

WHAT COUNTS.
 - A find is: one sentence; where on the wheel it is (ring, items, angle: enough for a picture); one example step by step; and right under it where it does NOT fit and out of how many places. Always 'k of n', with the list.
 - A lead that was seen only after looking is NOT thrown away. An arbitrary rule cannot be found any other way. Write it down as a candidate and try it on other material: another quarter, another ring, leaf f66r, the column of f49v, another hand.
 - A match is a whole item of the wheel, or a rule that repeats. Two shared glyphs with a long inscription explain every word and count for nothing.
 - Do not pick two pretty cases. Do not invent a step a finger cannot do. Do not turn the text into an alphabet that is not the alphabet of the text.
 - Success is a procedure of three to five steps by finger that gives the same thing every time and fits TWO INDEPENDENT THINGS AT ONCE (say the seam of the text and the pairs of leaf f66r).
 - Do not start with statistics and do not think in entropy. Count only to say 'k of n'; where it is cheap, add how often the same count comes on a wheel with its items dealt anew, as one more piece of information next to the find, never as a verdict on it.
 - Trust the scan over the transcription: cut the place out and look.
 - If your regularity is on the wheel under no reading, say which readings you tried and what the nearest miss was, and then say what on the wheel near where you looked is still unexplained. An unexplained feature of the drawing is a result: somebody drew it for a reason.

THE WHEEL AND THE LEAF, as the project reads them (EVA; marks, that is single signs between words, in square brackets; 169v 170 171 172 195 are signs that stand almost nowhere else; r? is read with doubt):
 ring 1, clockwise from its start bar: [v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin
 ring 2, the row, one of its four copies: o l d r v x k m f 169v t r? 170 171 y c 172 (the third and fourth copy write p where the first two write f)
 ring 3: daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]
 ring 4: [o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]
 outside the wheel over the start of ring 1: dairal. The centre: four figures and eight inscriptions (wheel page, 'Střed').
 leaf f66r, in the same sheet: a column of 15 words (rary sals qor dary ykeol saly salf fary qotesy ykaly doly saiin qokal qolsa raral), a column of 34 single signs (y o s sh y d o f 169 x air d sh y f f y o d s f c 172 x t o 195 l r t o x p d) and a line of text next to nearly every sign (f66r.50 to f66r.81). Which signs belong to which word is being corrected by RemoteFox (salf has y and f, not f f); treat the grouping from saly down as open.
 Item by item with angles: ${PACK}. Scans: ${REPO}/data/scans/f57v.jpg (centre of the wheel at pixel 1728, 1459), ${REPO}/data/scans/f66r.jpg. The virtual wheel, rings and centre turning apart: ${REPO}/scripts/f57v_virtual_wheel.py. The book: ${REPO}/data/ZL3b-n.txt through the project modules in ${REPO}/scripts (label_pages.read(), corpus.paragraphs(...), word_parts.split(word) = start / core / ending, lines.GLYPHS). The tables of measured facts with their codes: ${REPO}/docs/FAKTA.md. How the text behaves, in words: ${REPO}/VLASTNOSTI.md and ${REPO}/SIFRA.md.

FOUND TODAY, yours to use:
 - The seam on the wheel (above). It also works on leaf f66r: 193 of 254 words inside lines carry the commonest start of their place (words of a line in shuffled order: 159). Read so, the start of a word (o, d, qo, y, s, nothing) is glue between two words.
 - The opening of ring 3 stands three times in the book, in three hands: wheel daiin otey ofchey shes; f66r.50 pdaiin oteedy opchedy chap ...; f86v5.7 pdaiin qoteedy opchey qopor ... With the starts off, word 2 is teedy on both pages and word 3 is fchey on the wheel, pchey on f86v5: what differs is the start, the number of e, d before the last y, and f or p.
 - Equal quarters of the wheel exist only by count of items, and then ring 1 (13, 13, 13, 12) and ring 3 (8, 8, 8, 7) are cut on the same four rays; ring 4 has 27 signs and then five words that hold the sign of the same cell of the quarter before (ar > dar, o > teodar, y > sheky, t > oteeody).
 - Read as a circle, the column of signs of f66r walks forward along the row: the next sign stands 1 to 8 places on in 17 neighbouring pairs of 22. And the signs of one block may name one position of the two discs: with the inner disc turned 107.8 degrees, y of ring 4 stands under o of the row and o under y at once.
 - Sign by sign through ring 4 and the row no letters of a language come out: the row is no alphabet of a language. Do not go that way again.

WORKING RULES. Write only inside ${SCRATCH}/<your key>/ (make it): scripts, outputs, cut pictures. Change nothing in the repository, no commits, no network. Python is run from ${REPO}/data as: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <your script>. The machine is a Raspberry Pi 5 with other work running: no process pools, nothing that runs longer than about five minutes.`

const RETURN = `WHAT TO RETURN. Your regularity written as the table you looked for; every hypothesis you formed, each with: a name; the procedure by hand; where on the wheel it is; the worked example step by step; where it fits (k of n, the list); where it does not (the list); what it would mean for how the aid is used (where the open text enters, what the state is, what gets written); the next cheapest look that would strengthen or weaken it; how much you believe it and why. Then the ways of reading you tried, the nearest miss, what near your regularity stays unexplained on the wheel, and what you saw on the scan.`

const AGENTS = [
  {
    key: 'zacatek_radku',
    task: `YOUR REGULARITY (key 'zacatek_radku'): THE EXTRA SIGN AT THE START OF A LINE. The first word of a line often carries one sign more than the same word inside a line (FAKTA A21, A23 and the records they point to): before ch it is y in 40 % and d in 33 %, before o it is s in 58 %, before sh it is d in 51 %. That is a ready table 'extra sign x start of the word'. Where is it on the wheel? And is the column of 34 single signs on leaf f66r, one before nearly every line, the same thing written apart from the line (compare the sign before a line with the first sign of the line, with the extra signs the book puts before such a start, and with the column of single signs on f49v)? If the sign before the line is what a writer puts when he begins a line, what does he read it off: the place where the wheel stands, the last thing of the line before, the count of lines? Use the walk of the sign column along the row (above).`,
  },
  {
    key: 'prvni_radek',
    task: `YOUR REGULARITY (key 'prvni_radek'): THE FIRST LINE OF A PARAGRAPH. Its first word carries a tall sign more: p 182 times, t 94, k 34, f 14; and in a first line p and f stand where k and t stand elsewhere (working page, trial 9, and the FAKTA rows it names). The row of the wheel writes one place as f in two quarters and as p in the other two; k and t lie mirrored round that place; pdaiin opens the two paragraphs that repeat the opening of ring 3. Where does the wheel say 'when you begin, put p'? What have the start bar of the rings, the word dairal outside, the mark v at the bar, and the four quarters to do with beginning: is a paragraph a new setting, a quarter, a turn back to the bar? Which paragraphs of the book begin like a ring begins?`,
  },
  {
    key: 'konec_radku',
    task: `YOUR REGULARITY (key 'konec_radku'): THE END OF A LINE. The last word of a line ends in am, m, ry, ly far more often than words inside a line; m stands for r and l there; oly loses its y to ol and ary to ar, or the other way (FAKTA A28 to A33 and ${REPO}/docs/pozorovani/konec_radku_m.md). Where is the end of a line on the wheel: the mark m of the pair [l][m] and the eighth place of the row, the words rkedam and daram, the last items of every ring before its start bar (saiin; daro [v]; [x][s][l]), the last places of the row (y c 172)? Is 'end of line' a place where the wheel has run round, a quarter boundary, the bar? What does the wheel give when a line ends and what when the next begins (work with the agent's question on the start of a line in mind: the two are one joint).`,
  },
  {
    key: 'vysoky_znak',
    task: `YOUR REGULARITY (key 'vysoky_znak'): THE TALL SIGNS. k and t are free forms of one place, and so are p and f; after a word ending in l the next word gets a tall sign less often, after n and y more often (FAKTA D18); the choice between k and t runs in stretches of lines (on leaf f66r lines 51 to 62 have k 53 times and t 11, lines 73 to 76 k 6 and t 15; line 51 has k in all eight words); a tall sign set in a bench (cth ckh cph cfh) stands on no ring of the wheel though the row has k, t, f/p and the half bench c. Is k against t a switch that the wheel sets: a quarter, a half (f in two quarters, p in two), the side of the quarter's axis, a position of the two discs? Where on the wheel do k and t, p and f stand against each other, and what stands with each? If a stretch of lines has one tall sign, what on the leaf or on the wheel says which.`,
  },
  {
    key: 'pocty',
    task: `YOUR REGULARITY (key 'pocty'): THE COUNTS. A word carries a run of e of none, one, two or three (okey okeey; the leaf writes oteedy where the wheel writes otey), and the sign of the a family carries one, two or three strokes (ain aiin aiir). RemoteFox holds aiin to be one sign; the quarters of the wheel say the same thing four times with another number of e (working page, trial 11); ring 1 has okey, okeey, okees, ring 3 eeety and deeodal and okeeod / lkeeol. What on the wheel is a count: the four quarters, the place inside a quarter, the number of items between two marks, how far the inner disc is turned? Is the number of e what a writer reads off when the wheel has gone one, two, three steps? Take the pairs of writings of one word that differ only in the count (in the three openings, on the wheel, in the book) and look for what the count goes with.`,
  },
  {
    key: 'stavba_slova',
    task: `YOUR REGULARITY (key 'stavba_slova'): HOW A WORD IS BUILT. A word is a start, a core and an ending, or a front piece, a number of e and a back piece; which starts go with which cores and endings is tabulated by hand (${REPO}/docs/pozorovani/spojeni_prechody.md); a machine of two discs of seventeen pieces each with a counter of e writes a vocabulary like the book's (${REPO}/docs/hypotezy_agenti/mechanismus.md, section M7, and FAKTA A14, A16, A22). RemoteFox recalls: 'a wheel of 17 with some rewrite rules gave about the same vocabulary, and then we found the wheel on that page, which has 17 places and rewrite rules with some pairs'. The row has seventeen places four times; ring 4 has 27 signs and five words. Are the seventeen places pieces of words, and which: write the front pieces and the back pieces the text really uses next to the row and next to ring 4 and look. Do the words of rings 1 and 3 walk through the pieces like examples (the same middle with other edges: okey okeey okees; kedar dkedar rkedam; daiin saiin daiir aiin; okeeod lkeeol)? If a word is two places and a count, where does the open text come in: what would a writer look up to write aqua?`,
  },
  {
    key: 'sev_zbytek',
    task: `YOUR REGULARITY (key 'sev_zbytek'): WHAT IS MISSING FROM THE SEAM. The seam is found on the wheel (the model section). Take it further. (1) The commonest seam of the text, y > qo, is not there; neither is n > ch nor r > a; the wheel has one word with q (qokar) and one that begins with a bench (chedaiin). Where does q come from: is it on ring 4, in the centre, on leaf f66r, in the turning of the discs, or is it what the writer adds when something else holds (look at where qokar stands and what stands round it)? (2) Only the last mark of a group is the end; what is the first mark, and the middle one of [d][o][l]? (3) The two groups that do not fit, [o][d] okeeod and [sh] kedar, and the one place where a word wears its marks (o d okeeod, l o lkeeol). (4) On leaf f66r 61 of 254 words inside lines do NOT carry the commonest start of their place, and line f86v5.7 writes qoteedy where the wheel and f66r write otey and oteedy: is the exception itself written by a rule (the line, the sign before it, the word of the column, the hand)? (5) Ring 4 and the centre were not read for the seam item by item with the same care: do it.`,
  },
]

const REPORT = {
  type: 'object',
  properties: {
    regularity: { type: 'string' },
    table_from_text: { type: 'string', description: 'The regularity written as the table you looked for, with the numbers of the text.' },
    hypotheses: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          procedure: { type: 'string', description: 'What a person does by hand, step by step.' },
          on_the_wheel: { type: 'string', description: 'Ring, items and angles: enough to draw it.' },
          example: { type: 'string', description: 'One example step by step.' },
          fits: { type: 'string', description: 'k of n and the list.' },
          misfits: { type: 'string', description: 'The list of places where it does not fit.' },
          meaning_for_use: { type: 'string', description: 'Where the open text enters, what the state is, what gets written.' },
          next_look: { type: 'string' },
          belief: { type: 'number' },
          why: { type: 'string' },
        },
        required: ['name', 'procedure', 'on_the_wheel', 'example', 'fits', 'misfits', 'meaning_for_use', 'next_look', 'belief', 'why'],
      },
    },
    readings_tried: { type: 'array', items: { type: 'string' } },
    nearest_miss: { type: 'string' },
    unexplained: { type: 'array', items: { type: 'string' } },
    scan_observations: { type: 'array', items: { type: 'string' } },
    files: { type: 'array', items: { type: 'string' } },
  },
  required: ['regularity', 'table_from_text', 'hypotheses', 'readings_tried', 'nearest_miss', 'unexplained', 'files'],
}

const PROCEDURES = {
  type: 'object',
  properties: {
    procedures: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          name: { type: 'string' },
          encipher_steps: { type: 'string' },
          decipher_steps: { type: 'string' },
          example: { type: 'string', description: 'The procedure run by hand on pdaiin oteedy opchedy and on line f66r.51, step by step, with what comes out.' },
          built_from: { type: 'string', description: 'Which finds of which agents it is put together from.' },
          fits: { type: 'string' },
          contradicts: { type: 'string' },
          unexplained: { type: 'string' },
          next_looks: { type: 'string', description: 'The cheapest looks that would tell this procedure from its rivals.' },
          belief: { type: 'number' },
        },
        required: ['name', 'encipher_steps', 'decipher_steps', 'example', 'built_from', 'fits', 'contradicts', 'unexplained', 'next_looks', 'belief'],
      },
    },
    map: { type: 'string', description: 'Every part of the wheel and of the leaf with what it is for in each procedure, and the parts no procedure uses.' },
    look_first: { type: 'array', items: { type: 'string' } },
    for_remotefox: { type: 'string', description: 'Ten plain sentences: what the seven saw, which ways of using the aid they add up to, where they disagree, what to look at first.' },
    files: { type: 'array', items: { type: 'string' } },
  },
  required: ['procedures', 'map', 'look_first', 'for_remotefox'],
}

phase('Pravidelnosti')
const reports = (await parallel(AGENTS.map(one => () =>
  agent(`${FRAME}\n\n${one.task}\n\n${RETURN}`, { label: `pravidelnost:${one.key}`, phase: 'Pravidelnosti', schema: REPORT })
    .then(report => (report ? { key: one.key, report } : null))
))).filter(Boolean)
log(`${reports.length} of ${AGENTS.length} agents returned a report`)

phase('Postupy')
const procedures = await agent(`${FRAME}

YOUR PART: PUT IT TOGETHER. Seven agents each took one measured regularity of the text and looked for it on the wheel. Their reports follow; their files are in ${SCRATCH}/<key>/. You are the one who asks what kind of aid all of it describes. Build the candidate PROCEDURES OF USE: how a person enciphers a word with this wheel, step by step by hand, and how he deciphers it. Three to six candidates, each put together from the finds (say from which), each run by hand on pdaiin oteedy opchedy, the opening of line f66r.50, and on line f66r.51 (sair shekey qokeedar okal okedy qokeedy qokal okedy qokshd), with what comes out written down. For each: what of the seven reports it fits, what contradicts it, what on the wheel and on the leaf it leaves unexplained. Where two agents saw the same part of the wheel doing two different things, say so and say which look would decide. Do not average the candidates into one cautious statement and do not end with 'not shown': rank them, say which you would bet on and why, and name the cheapest looks that would tell them apart. Then make the map: every part of the wheel (each ring, the marks, the row, the four quarters, the start bar, dairal, the centre with its figures and inscriptions) and of the leaf (the column of words, the column of signs, the lines) with what it is for in each procedure, and the parts that no procedure uses. Write only inside ${SCRATCH}/postupy/ (make it).

THE SEVEN REPORTS:
${JSON.stringify(reports, null, 1)}`, { label: 'postupy', phase: 'Postupy', schema: PROCEDURES })

return { reports, procedures }
