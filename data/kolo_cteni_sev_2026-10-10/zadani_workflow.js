export const meta = {
  name: 'kolo-cteni-sev',
  description: 'Three readers take the seam rule (mark group = end of what stands, start of the next word = glue) as the rewrite rules of the f57v wheel, take the glue off and say what is left; every proposed reading goes to a checker',
  phases: [
    { title: 'Cteni', detail: 'three readers: what is left without the glue; the rings as a table of examples; the same thing written twice' },
    { title: 'Overeni', detail: 'one checker per proposed reading: recompute, recount free choices, same reading on a control' },
  ],
}

const REPO = '/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich'
const PACK = '/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog/pack.json'
const SCRATCH = '/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/sev'

const PREMISE = `THE PREMISE OF THIS RUN. It is given; you work inside it and do not argue with it. It is written out with a table, a picture and numbers in ${REPO}/remotefox_analyza_kola.md, section 'Značky a slovo jako příklad pravidla' (read that section whole before anything else, with its picture ${REPO}/images/teorie/sev_jako_tabulka.png, the sub-section after it, and the record I90 in ${REPO}/ZNACKY.md that it links; the script is ${REPO}/scripts/f57v_mark_readings.py).
 1. The text has one tie between neighbouring words, the seam: the last sign of a word decides how the next word starts. As a table: after this end, before this first sign of the rest of the word, this start. The starts are o, d, qo, y, s, or nothing (project module word_parts: start / core / ending).
 2. A group of marks on rings 1 and 3 with the word after it is an EXAMPLE of that table: the last mark of the group is read as 'the end of what already stands', and the word after it has the start the text gives most often after such an end and before such a rest (12 groups of 14; after a mark 8 times of 8 in ring 1, after a word 8 of 19).
 3. So rings 1 and 3 are a list of entries 'end of what stands' > 'the next word in the form it gets after that end', and THE START OF A WORD IS GLUE BETWEEN TWO WORDS, NOT PART OF THE MESSAGE.
These are the rewrite rules RemoteFox means. A first run of readers this morning was briefed before that section existed and took 'pair as a rewrite rule' in other senses (letter for letter, swap, frame); that is why there is this run.`

const DATA = `THE DATA, as the project reads it (EVA transcription; 169v, 170, 171, 172 and 195 are signs that stand almost nowhere else in the book; r? is a sign read with doubt; marks, that is single signs standing between words, are in square brackets):
 ring 1, clockwise from its start bar: [v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin
 ring 2 (the row), one of its four copies: o l d r v x k m f 169v t r? 170 171 y c 172 (the third and fourth copy write p where the first two write f)
 ring 3: daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]
 ring 4: [o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]
 outside the wheel, over the start of ring 1, one word: dairal
 leaf f66r: a column of 15 words, a column of 34 single signs, a line of text next to nearly every sign (lines f66r.50 to f66r.81). Words and their signs as the project reads them: rary: y o | sals: s sh | qor: y d o | dary: f 169 | ykeol: x air d | saly: sh y | salf: f f | fary: y o | qotesy: d s f | ykaly: c 172 | doly: x t | saiin: o 195 l | qokal: r t | qolsa: o x p | raral: d. RemoteFox corrects this (10. 10. 2026) and is finishing his own transcript: ykeol: x air; saly: d sh; salf: y f; the project's rule slips at raral too (probably p d, and qolsa o x). Treat the blocks from saly down as uncertain.
 Item by item with angles, and the leaf line by line: ${PACK} (it carries the project's blocks). Scans: ${REPO}/data/scans/f57v.jpg (centre of the wheel at pixel 1728, 1459), ${REPO}/data/scans/f66r.jpg, and for f86v5 ${REPO}/data/scans/c_86v_part_part_of_85_86_foldout.jpg. The whole book: ${REPO}/data/ZL3b-n.txt, read through the project modules in ${REPO}/scripts (label_pages.read() gives every locus of every page with the hand; corpus.paragraphs(metrics.LAYERS['bucket'] + ('merged',), hands='123') gives the text the seam table was counted on; word_parts.split(word) cuts start / core / ending; lines.GLYPHS cuts a word into glyphs). 675 texts of the period in 87 languages and kinds: ${REPO}/data/period/ (list in ${REPO}/data/JAZYKY.md, lm_gain.read_text(name)).`

const KNOWN = `WHAT IS KNOWN. Build on it, do not repeat it.
 1. Going sign by sign through ring 4 and the row gives no letters of a language: the row has seventeen different signs, five of which the book writes nowhere else, and 40 % of the glyphs of the text (e, a, ch, sh, q, strokes i, n) stand on neither sign ring. The mark pairs are not letter-for-letter changes. (Working page ${REPO}/remotefox_analyza_spojeni_dokumentu.md, trials 24 and 25; reports in ${REPO}/data/kolo_dve_nastaveni_2026-10-10/hlaseni/ and ${REPO}/data/kolo_cteni_2026-10-10/hlaseni/.)
 2. The seam rule works on leaf f66r: of its 254 words that follow a word in their line, 193 carry the commonest start of their place; with the words of every line in shuffled order 159.4 on average and never 193 in 2000 shuffles. Script and output: ${REPO}/data/kolo_cteni_2026-10-10/hlavni/glue_off.py and glue_off_run.txt.
 3. ONE TEXT IS HELD THREE TIMES. The opening of ring 3 is also the opening of two paragraphs, in three hands: wheel (hand 1) daiin otey ofchey shes; f66r.50 (hand 5) pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals; f86v5.7 (hand 2) pdaiin qoteedy opchey qopor otol kshdy qopcheey shdar,fchcfhy. It is the only three-word paragraph opening of the book that repeats (734 openings). With the starts taken off by the premise: wheel daiin tey fchey shes; f66r.50 pdaiin teedy pchedy chap chefchy shddy pches cholpchd kedals; f86v5.7 pdaiin teedy pchey por tol kshdy pcheey shdar fchcfhy. Word 2 is teedy on both pages (written oteedy and qoteedy), word 3 is fchey on the wheel and pchey on f86v5. What still differs: the paragraph letter p, the number of e, d before the last y, f or p. The starts fit the rule 3 of 3 on the wheel, 6 of 8 in f66r.50, 4 of 8 in f86v5.7. Further on, f66r.50 follows ring 3 (shes > ypches, okeeod > okedals); f86v5.7 does not. On the next page, f86v6.36 begins dairal daiin and f86v6.40 begins daiin ar qotal (ring 3 ends daiin aiin otal daro); nobody has counted that against chance.
 4. Line f66r.51 without its starts: sair shekey keedar kal kedy keedy kal kedy kshd (qo after -y four times of four, o after -r, nothing before sh).
 5. The two lines of one block of f66r share nothing column by column, also with start and tall sign set aside (the rest of the word is equal in 2 of 160 columns). 'Two lines of a block are one text under two settings' has failed in every form tried.
 6. Do not redo: words tagged with the state they were written in (the last sign of the word before) do not depend on each other more than the written words do (0.000 to 0.002 bit a word; a language enciphered that way shows 0.010 to 0.101). And a language in which only the start of a word is set by the state keeps 0.040 to 0.302 bit between neighbouring words in the cipher text itself, where the manuscript has 0.002 to 0.015: if the start is glue, the rest of the word is still not a sentence of words by that measure. (Working page, trial 23; ${REPO}/scripts/state_tagged_words.py.) So the question here is not whether the rest is a sentence but WHAT THE REST IS.
 7. How the project cuts a word: start / core / ending (word_parts), or front piece / number of e / back piece. A machine of two discs of seventeen pieces each with a counter of e writes a vocabulary like the book's (${REPO}/docs/hypotezy_agenti/mechanismus.md, section M7; ${REPO}/docs/FAKTA.md rows A14, A16, A22). RemoteFox recalls it so: 'a wheel of 17 with some rewrite rules gave about the same vocabulary as the Voynich normalised to the corpus with spaces done right, and then we found the wheel on that page, which has 17 places and rewrite rules with some pairs'.
 8. RemoteFox holds: aiin (ain, air, aiir, ar) is ONE sign written with several strokes; a tall sign set in a bench (cth ckh cph cfh) is a compound; the wheel is two discs (ring 1 + row outside, ring 3 + ring 4 inside); cleartext leaks into the ciphertext in places.`

const COMMON = `You are one of three independent readers of one object. You work alone; two others read it through other lenses. Everything you need is on disk or below.

THE OBJECT. Voynich manuscript, leaf f57v: a wheel with four rings of writing round four figures. In the same sheet, leaf f66r: a column of words, a column of single signs and a line of text next to nearly every sign. The repository is at ${REPO}; its documents are Czech and written for its owner RemoteFox.

THE AXIOM. It is RemoteFox's; you work inside it. The wheel is an aid for enciphering and deciphering, made and used by a person of the 15th century with a quill. Rings 1 and 3 carry the REWRITE RULES of the aid.

${PREMISE}

WHAT HE ASKED FOR, in his own words (Czech): "ocividne vezmes pdaiin, nakonfigurujes nejak kolo a pak to zkousis rozkladat a hledat a cumet co z toho vyleze za cleartext ... uplne vidim jak v tom hrajou roli ty pary co tam jsou zmineny a mozna i ty slova kolem ... nejaky ty rewrite rules na zaklade paru pismen ... pustit agenta co si vezme ty rewrite rules, jakoze ty pismena co tam jsou, a zkusi na zaklade toho co to je za pismena odhadnout co to muze byt? jakoze ... co tam stoji za vetu a co to muze byt?"
In plain steps under the premise: take the rules; undo them, that is take the glue off; look at what is left; and from what is left guess what it can be: what stands there, what kind of text, in which language. This is reading and guessing by someone who knows medieval Latin, the Italian and German vernaculars and Czech, the habits of scribes, and how people of the 15th century built and described cipher aids. Statistics only where they check a reading.

${DATA}

${KNOWN}

HOW NOT TO FOOL YOURSELF. Readings of this book die of one illness: with enough free choices anything reads.
 a. A reading is a TABLE (what becomes what, or what means what) and an ORDER OF STEPS a person can follow by hand. Nothing counts without both.
 b. Build it on a small part that you name. Then apply the same table, unchanged, to parts you did not look at while building, and write down exactly what comes out, readable or not. A mending after seeing the unseen part is a free choice and is counted.
 c. Count the entries you were free to set against the signs or words they account for.
 d. 'Nothing readable is left; this is what I tried and this is what the rest looks like' is a full result and the expected one. A guess at the KIND of thing ('the rest is a count', 'the rest is two pieces, each one of about seventeen', 'the rest is a syllable') is a result when you say what would show it wrong and test it on a part you did not build on.
 e. If the scan shows something the transcription does not, say where.

WORKING RULES. Write only inside ${SCRATCH}/cteni_<your key>/ (make it): scripts and outputs; cut pictures only when you need to look, and keep them small. Change nothing in the repository, no commits, no network. Python is run from ${REPO}/data as: PYTHONPATH=../scripts uv run --project .. python <your script>. The machine is a Raspberry Pi 5: no process pools, nothing that runs longer than about five minutes.

WHAT TO RETURN. Your structured report: the step on his example (pdaiin and the line it opens, f66r.50, and the line under it, f66r.51: which rule you undo at every word, what is left, what you do with what is left, what comes out); your proposals, each with table, steps, what it was built on, what it reads there, the unseen parts and exactly what it reads there, the count of free choices and of signs or words explained, the language, what it could be, your confidence from 0 to 1 that it is real, and the cheapest way to show it wrong; your plain answer to his question (what is left when the rules are undone, and what can it be); observations.`

const LENSES = [
  {
    key: 'lepidlo',
    task: `YOUR LENS (key 'lepidlo'): TAKE THE GLUE OFF AND SAY WHAT IS LEFT. Undo the seam rule everywhere: on rings 1 and 3 (write every entry as end > word without its start), on the three writings of the opening, on all lines of leaf f66r, and on a few ordinary pages of hands 1, 2 and 3. Decide and write down how the undoing works by hand: the reader sees the end of the word before and the word; which start does he take off, and when does he take nothing off (a word whose start is not the one the table gives: is that start then part of the word, or an exception to be noted)? What about the first word of a line and of a paragraph (the paragraph letter p, the sign before a line on f66r)? Then look at what is left. How many different rests are there on the leaf and in the book, and how are they built (tall sign, bench, number of e, ending; front piece / number of e / back piece)? Do words that were written differently become the same rest (okal and qokal > kal)? What can a rest be: one sign of an alphabet of about seventeen (compare with the row and with the machine of two discs of seventeen pieces), a pair of such signs (front piece and back piece as two places), a number (the runs of e and of the strokes in aiin look like counts), a syllable, a word? For each guess make the table, build it on line f66r.51 and the first half of ring 3, and say exactly what it gives on line f66r.50, on the second half of ring 3, on ring 1 and on f86v5.7. Use the one text held three times as the test of what belongs to the message: what is the same in all three writings after your undoing, and what is not. If a rest is two places of seventeen, write the leaf out as pairs of places and look at that as a text: which letters would those be, what kind of text has such pairs.`,
  },
  {
    key: 'priklady',
    task: `YOUR LENS (key 'priklady'): THE RINGS AS A TABLE OF EXAMPLES. WHAT DOES THE TABLE LIST, AND WHAT STANDS BEFORE IT? Under the premise write rings 3 and 1 out as entries: the end named by the last mark of a group, then the word or words that follow, each with its start taken off where the rule gives it. Then read the table as a table. Which ends does it cover, which does it leave out, and in what order do they come (the order of the row of seventeen? the order of how common an end is in the text? the marks take 27 of their 31 row signs from the first nine places of the row)? Which words were chosen as the examples, and why those: the commonest words of the hand, or a set that walks through the pieces a word is built of (the same middle with other edges: okey okeey okees, kedar dkedar rkedam, daiin saiin daiir aiin, sos soeos, okeeod lkeeol, dal ddal)? Does it look like the tables a scribe of the 15th century knew: a paradigm from the grammar book (one word through its endings), a syllabary (ba be bi bo bu), a table of abbreviations, a cipher key with pairs? What do the first marks of a group do, when only the last is the end (is the first the end of the entry before, a second end for which the same example holds, the start that is to be put)? The two groups that do not fit (o d > okeeod, sh > kedar) and the one place where a word is dressed in its marks (o d okeeod, l o lkeeol): what are they under the premise? Then the words BEFORE the table: daiin otey ofchey shes is running text in which the rule holds 3 times of 3, and the book writes it twice more as the opening of a paragraph. What can four words be that stand at the head of a table of rules and at the head of two paragraphs: a formula (which, in which language, how long), a title, the first example? Say what the three writings allow and what they forbid, and what the entry [172] daiin aiin otal daro [v] at the end of ring 3 and the lone word dairal outside the wheel are in your reading. Test every statement about the table on ring 4, on the column of signs of the leaf and on another ring text of the book (for example f67v1, f68v1, f57v's own centre) that you did not build on.`,
  },
  {
    key: 'dvoji',
    task: `YOUR LENS (key 'dvoji'): THE SAME THING WRITTEN TWICE: WHAT IS RULE, WHAT IS SETTING, WHAT IS MESSAGE. RemoteFox holds that leaf f66r carries one text read through two settings. Between the two lines of a block that failed. But the book does hold texts twice: the opening of ring 3 three times in three hands (known item 3), and many runs of three words that stand again elsewhere once free forms are merged (a checker of the first run counted 937 such runs in hands 2 and 3 and 26 in hand 1; his scripts are in ${REPO}/data/kolo_cteni_2026-10-10/overeni_cteni_veta_1/). Collect the places where the same run of words is written at least twice, as strictly as you can (start with the three openings; then runs of three and more words equal once the start is taken off by the premise and e-runs, d before the last y, k/t and p/f are set aside; say exactly which classes you use and keep a strict and a loose list). For every pair of writings line the words up and tabulate what differs: the start, the number of e, d before y, the tall sign, the bench, the ending. Then for every kind of difference ask what it goes with: (1) the end of the word before it, which is the rule of the premise, glue; (2) the hand, the page, the sheet or the place in the book, which would be a setting that stays for a stretch; (3) the place in the line or the paragraph; (4) nothing you can find, which leaves free choice of the scribe or message. Say for each part of a word which of the four it is, with the counts, and say which differences NEVER occur between two writings of the same run: that part is the candidate for the message. If a setting shows (a difference that goes with page or hand), write it as a table 'setting A writes this where setting B writes that' built on half of the pairs, and say what it gives on the other half, on the three openings, and between the wheel (hand 1) and leaf f66r.50. Then answer his question from this side: when rule and setting are taken off both writings, what is left, how many different such rests does the book have, and what can they be.`,
  },
]

const REPORT = {
  type: 'object',
  properties: {
    lens: { type: 'string' },
    step_on_example: { type: 'string', description: 'Your procedure shown on pdaiin, line f66r.50 and line f66r.51, word by word: which rule is undone, what is left, what is done with it, what comes out.' },
    proposals: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          title: { type: 'string' },
          table: { type: 'string', description: 'The whole table.' },
          steps: { type: 'string' },
          built_on: { type: 'string' },
          reads: { type: 'string', description: 'Exactly what comes out on the part it was built on.' },
          unseen_parts: { type: 'string' },
          unseen_reads: { type: 'string', description: 'Exactly what comes out on the unseen parts, readable or not.' },
          free_choices: { type: 'integer' },
          explained: { type: 'integer', description: 'Signs or words the table accounts for.' },
          language: { type: 'string' },
          what_it_could_be: { type: 'string' },
          confidence: { type: 'number', description: '0 to 1: that this is real and not made by the free choices.' },
          how_to_kill: { type: 'string' },
        },
        required: ['title', 'table', 'steps', 'built_on', 'reads', 'unseen_parts', 'unseen_reads', 'free_choices', 'explained', 'what_it_could_be', 'confidence', 'how_to_kill'],
      },
    },
    what_is_left_and_what_it_can_be: { type: 'string', description: 'Your plain answer to his question.' },
    nothing_readable: { type: 'boolean' },
    observations: { type: 'array', items: { type: 'string' } },
    scan_observations: { type: 'array', items: { type: 'string' } },
    files: { type: 'array', items: { type: 'string' } },
  },
  required: ['lens', 'step_on_example', 'proposals', 'what_is_left_and_what_it_can_be', 'nothing_readable', 'observations', 'files'],
}

const VERDICT = {
  type: 'object',
  properties: {
    title: { type: 'string' },
    survives: { type: 'boolean' },
    recomputed: { type: 'string', description: 'What came out when you applied the table and steps yourself, on the built-on part, on the named unseen parts and on one more part of your own choice.' },
    free_choices_recount: { type: 'integer' },
    control: { type: 'string', description: 'The same kind of reading or statement built with the same freedom on a text that cannot carry it, and how well it did.' },
    problems: { type: 'array', items: { type: 'string' } },
    what_survives: { type: 'string' },
    files: { type: 'array', items: { type: 'string' } },
  },
  required: ['title', 'survives', 'recomputed', 'control', 'problems', 'what_survives'],
}

const MOST = 2
const FLOOR = 0.15

const results = await pipeline(
  LENSES,
  lens => agent(`${COMMON}\n\n${lens.task}`, { label: `ctenar:${lens.key}`, phase: 'Cteni', schema: REPORT }),
  async (report, lens) => {
    if (!report) {
      log(`reader ${lens.key} returned nothing`)
      return { lens: lens.key, report: null, verdicts: [] }
    }
    const ranked = [...report.proposals].sort((one, other) => other.confidence - one.confidence)
    const chosen = ranked.filter(proposal => proposal.confidence >= FLOOR).slice(0, MOST)
    const left = ranked.length - chosen.length
    if (left > 0) {
      log(`reader ${lens.key}: ${left} of ${ranked.length} proposals not sent to a checker (confidence under ${FLOOR} or beyond the first ${MOST})`)
    }
    const verdicts = await parallel(chosen.map((proposal, number) => () =>
      agent(`You are checking a statement about the wheel on leaf f57v of the Voynich manuscript and the text of the book that another reader proposed. Your job is to break it. Readings of this book die of one illness: with enough free choices anything reads. Assume this one has it until shown otherwise.

The reader worked inside a premise that you take as given too and do not attack: ${PREMISE}

${DATA}

${KNOWN}

THE PROPOSAL (from the reader with the lens '${lens.key}'):
${JSON.stringify(proposal, null, 1)}

The reader's files are in ${SCRATCH}/cteni_${lens.key}/.

DO THREE THINGS.
 1. Apply its table and its steps yourself, mechanically (write the few lines of Python that do it), to the part it was built on, to the unseen parts it names and to one more part that you choose. Does the same come out as claimed? Is what comes out on your own part of the same quality?
 2. Recount the free choices: every table entry, every class of forms merged, every 'here the rule is not undone', every choice of which writing is the base, every word break. Set them against what the statement accounts for.
 3. Control: make the same kind of statement, with the same freedom and about the same effort, on a text that cannot carry it: the same lines with their words in shuffled order, a ring with its marks dealt anew among the gaps between its words, pairs of lines that are NOT two writings of one thing, or a text of the period from ${REPO}/data/period/ enciphered so that only the start of a word depends on the end of the word before. If the control does about as well, the proposal is refuted.
Default to survives = false unless the statement clearly stands on parts it was not built on and the control clearly fails. Say what, if anything, is left standing: an observation can survive when the reading does not.

Write only inside ${SCRATCH}/overeni_${lens.key}_${number + 1}/ (make it). Change nothing in the repository, no commits, no network. Python from ${REPO}/data as: PYTHONPATH=../scripts uv run --project .. python <your script>. Raspberry Pi 5: no process pools, nothing longer than about five minutes.`,
        { label: `overeni:${lens.key}:${number + 1}`, phase: 'Overeni', schema: VERDICT })
    ))
    return { lens: lens.key, report, verdicts: verdicts.filter(Boolean) }
  },
)

return { readers: results.filter(Boolean) }
