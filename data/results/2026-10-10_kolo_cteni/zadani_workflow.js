export const meta = {
  name: 'kolo-cteni',
  description: 'Three readers take the mark pairs of the f57v wheel as rewrite rules, read what comes out and guess what it can be; every proposed reading goes to a checker who tries to break it',
  phases: [
    { title: 'Cteni', detail: 'three independent readers: the marks as letters, the pairs as rules on words, the words around as a sentence' },
    { title: 'Overeni', detail: 'one checker per proposed reading: recompute, recount free choices, same reading on a control' },
  ],
}

const REPO = '/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich'
const SCRATCH = '/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog'

const DATA = `THE DATA, as the project reads it (EVA transcription; 169v, 170, 171, 172 and 195 are signs that stand almost nowhere else in the book; r? is a sign read with doubt; marks, that is single signs standing between words, are in square brackets):
 ring 1, clockwise from its start bar: [v] saly soeos [vs] [ar] okees [o] [d] soefchees [l] [m] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dydas [o] [k] sher saiin
 ring 2 (the row), one of its four copies: o l d r v x k m f 169v t r? 170 171 y c 172 (the third and fourth copy write p where the first two write f; c is the left half of a bench written alone)
 ring 3: daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar [yf] aros [s] [y] chedaiin [k] eeety [x] deeodal [vo] tchor [sh] kedar dal [172] daiin aiin otal daro [v]
 ring 4: [o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] [ar] [o] [r?] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]
 outside the wheel, over the start of ring 1, one word: dairal
 leaf f66r, word of the column and the signs next to it, top to bottom (project reading): rary: y o | sals: s sh | qor: y d o | dary: f 169 | ykeol: x air d | saly: sh y | salf: f f | fary: y o | qotesy: d s f | ykaly: c 172 | doly: x t | saiin: o 195 l | qokal: r t | qolsa: o x p | raral: d   (RemoteFox's own transcript of the first six blocks differs in two: ykeol: x air, saly: d sh)
 line f66r.50 (block rary, sign y, opens a paragraph): pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals
 line f66r.51 (block rary, sign o): sair shekey qokeedar okal okedy qokeedy qokal okedy qokshd
 line f66r.63 (sign y, opens a paragraph): pchof sholfordaiin qotar otalor fchedyr chedy dar odair ofaram
 Item by item with angles, and both readings of the leaf line by line: ${SCRATCH}/pack.json. Scans: ${REPO}/data/scans/f57v.jpg (centre of the wheel at pixel 1728, 1459), ${REPO}/data/scans/f66r.jpg. The whole book: ${REPO}/data/ZL3b-n.txt, read through the project modules in ${REPO}/scripts (label_pages.read() gives every locus of every page, pages.voynich_pages(), lines.GLYPHS cuts a word into glyphs). 675 texts of the period in 87 languages and kinds, for comparing letters: ${REPO}/data/period/ (list in ${REPO}/data/JAZYKY.md, lm_gain.read_text(name)).
 Read first: ${REPO}/remotefox_analyza_kola.md, chapters 'Prstence 1 a 3: rewrite rules' (up to and including 'Smer cteni'), 'Dve hypotezy o znacich textu' and 'Stred: ctyri postavy a osm napisu'; ${REPO}/remotefox_analyza_spojeni_dokumentu.md, chapters 'Albertiho sifra', 'Co z Albertiho muze byt nase', 'Prepisovaci pravidla', 'Radky listu pres kolo', 'Je kolo tabulka svu?'. (The headings are Czech with diacritics; grep for them.)`

const KNOWN = `WHAT IS KNOWN. Build on it, do not repeat it.
 1. Two lines of the leaf copy ring 3. Line f66r.50 follows it clockwise from the start bar: daiin > pdaiin, otey > oteedy, ofchey > opchedy, then chap chefchy shddy with nothing on the ring, shes > ypches, then cholpchd where the ring has the pair [o][d], okeeod > okedals where the ring has [l] right after okeeod. Line f66r.63 follows the end of ring 3 and steps over the bar: daiin > sholfordaiin, otal > otalor, daro > dar, then the first daiin after the bar > odair. Rings with their words dealt anew match as well in 0 and 8 of 1000 deals. No other of the 32 lines copies a ring. So for these two lines you hold one text twice: as the wheel writes it and as the leaf writes it.
 2. 'A word dressed in its marks' holds only for [o][d] okeeod and [l][o] lkeeol (2 of 15 groups; once in 200 by chance), one forward and one backward (okeeod ends od, lkeeol ends ol); the book has twins of both with the same middles (okod / lkol, okeod / lkeol, oteeod / lkeeol ...).
 3. The pairs of marks (ol, ok, od, ar, ly, sy) are common neighbours inside words of the book, in both orders; the wheel itself has [o][d] and [d][o], [l][o] and [o][l]. In ring 1 the marks that share a group fall into two classes that never mix: o d l m f k and a r s v y.
 4. Rings 1 and 3 are tied into a loop: ring 3 ends with the mark v and ring 1 begins with v; ring 1 ends with saiin and ring 3 begins with daiin.
 5. Going sign by sign through ring 4 and the row (word taken apart, inner disc set by the signs before the lines, row sign read over each sign of ring 4) has been tried in 11 400 ways, and every time what came out of one line was only COMPARED WITH THE OTHER LINE of its block: nothing. 40 % of the glyphs of the leaf (e, a, ch, sh, q, runs of i, n) stand on neither sign ring as a single sign; ring 4 has l five times, s and y three times, o r d x twice; one item of ring 4 stands under about two cells of the row, so 'ring 4 > row' is not a function. NOBODY HAS YET READ WHAT COMES OUT AS A TEXT. That is your work.
 6. The two lines of a block share nothing column by column: not words, not pieces of words, not single signs. Block salf has the same sign f before both of its lines and they have no word in common. 'The two lines are one text under two settings, sign for sign' is out in every form tried.
 7. Seen once, not yet checked by a second person: the signs of one block may name ONE position of the wheel, 'each sign of the block on ring 4 stands under the next sign of the block on the row, the last under the first'. By measured angle this holds for all signs of a block at once, within half a row cell, in the six blocks where it can be tested: rary and fary (y o) with the inner disc turned 107.8 degrees clockwise, qor (y d o) 351.6, doly (x t) 309.1, qokal (r t) 27.5, qolsa (o x p) 32.5.
 The four reports behind 1 and 5 to 7, with all numbers: ${SCRATCH}/report_zdroj.json, report_kusy.json, report_otoceni.json, report_pary.json.`

const COMMON = `You are one of three independent readers of one object. You work alone; two others read the same object through other lenses. Everything you need is on disk or below.

THE OBJECT. Voynich manuscript, leaf f57v: a wheel with four rings of writing round four figures. In the same sheet, leaf f66r: a column of 15 words, next to it a column of 34 single signs, and next to every sign a line of text. The project (repository at ${REPO}; its documents are Czech, written for its owner RemoteFox) reads the wheel as two discs on one pin: outer disc = ring 1 (words and marks) + ring 2 (a row of 17 signs written four times round); inner disc = ring 3 (words and marks) + ring 4 (28 single signs, the items aiin and ar, five words) + the centre.

THE AXIOM. It is RemoteFox's; you work inside it and do not argue with it. The wheel is an aid for enciphering and deciphering, made and used by a person of the 15th century with a quill; leaf f66r is a sheet where settings of the wheel are noted (the signs) next to text read through them. Rings 1 and 3 are not part of the mechanism: they are a written set of REWRITE RULES. Between their words stand groups of single signs, mostly pairs. His reading of the first quarter of ring 3, daiin otey ofchey shes [o][d] okeeod [l][o] lkeeol: 'a few words that say what to do, then two examples, each a pair of marks and the word that comes of them'. He also holds: aiin (and ain, air, aiir, ar) is ONE sign written with several strokes, which is why aiin stands on ring 4 among the single signs; the gallows set into a bench (cth ckh cph cfh) are compounds of signs the wheel has; cleartext leaks into the ciphertext in places, or falls out of it.

WHAT HE ASKED FOR, in his own words (Czech): "ocividne vezmes pdaiin, nakonfigurujes nejak kolo a pak to zkousis rozkladat a hledat a cumet co z toho vyleze za cleartext ... uplne vidim jak v tom hrajou roli ty pary co tam jsou zmineny a mozna i ty slova kolem ... nejaky ty rewrite rules na zaklade paru pismen ... pustit agenta co si vezme ty rewrite rules, jakoze ty pismena co tam jsou, a zkusi na zaklade toho co to je za pismena odhadnout co to muze byt? jakoze ... co tam stoji za vetu a co to muze byt?"
In plain steps: take the rewrite rules, that is the letters that stand there; set the wheel; take a word apart sign by sign; look the signs up; look at what comes out; and from WHICH letters come out, guess what it can be: what sentence stands there, in what language, what kind of text. This is reading and guessing: the work of someone who knows medieval Latin, the Italian and German vernaculars and Czech, the abbreviations of scribes, and the habits of people who made cipher aids and wrote down how to use them. It is not a measurement and nobody wants statistics from you except where they check a reading.

${DATA}

${KNOWN}

HOW NOT TO FOOL YOURSELF. Proposed readings of this book all die of one illness: with enough free choices anything reads.
 a. A reading is a TABLE (sign, group or word > what it becomes or what it means) and an ORDER OF STEPS that a person with the wheel in hand can follow. Nothing counts without both.
 b. Build it on a small part that you name. Then apply the same table, unchanged, to parts you did not look at while building, and write down exactly what comes out, readable or not. If you mend the table after seeing the unseen part, say so and count the mending as a free choice.
 c. Count: how many entries of the table were you free to set, and how many signs of text do they account for. Twelve free entries that read twenty signs read nothing.
 d. An abbreviation, a dropped letter or a doubled letter is a table entry too and holds everywhere.
 e. 'Nothing readable comes out; this is what I tried and this is what the letters look like' is a full result, and the expected one. A guess at the KIND of thing without a reading ('the marks are an alphabet in such an order', 'it is a list of names, not a sentence', 'these six signs behave as vowels') is also a result when you say what would show it wrong.
 f. If the scan shows something the transcription does not, say where (ring and angle, or line).

WORKING RULES. Write only inside ${SCRATCH}/cteni_<your key>/ (make it): scripts, outputs, crops. Change nothing in the repository, no commits, no network. Python is run from ${REPO}/data as: PYTHONPATH=../scripts uv run --project .. python <your script>. The machine is a Raspberry Pi 5 with other jobs running: no process pools, nothing that runs longer than about three minutes.

WHAT TO RETURN. Your structured report: the step on pdaiin (his example: how you set the wheel, how you take the word apart, where you look each sign up, what comes out); your proposals, each with table, steps, what it was built on, what it reads there, the unseen parts and exactly what it reads there, the count of free choices and of signs explained, the language, what it could be, your confidence from 0 to 1 that the reading is real, and the cheapest way to show it wrong; your plain answer to his question (which letters stand there, and what can it be); observations.`

const LENSES = [
  {
    key: 'znacky',
    task: `YOUR LENS (key 'znacky'): THE MARKS THEMSELVES AS LETTERS OF A TEXT. Take only the single signs: the marks of ring 1 ([v] | [vs][ar] | [o][d] | [l][m] | [f][o] | [sh] | [s][y] | [a][r] | [v][r] | [d][o][l] | [o][k]), the marks of ring 3 ([o][d] | [l][o] | [yf] | [s][y] | [k] | [x] | [vo] | [sh] | [172] | [v]), the single signs of ring 4 in their order with aiin and ar as signs, the row of seventeen, and the column of 34 signs on leaf f66r. Which letters are these: how many different, which repeat, which stand together, which never do, which stand only here? What can such a set be for a writer of the 15th century: an alphabet in some order (which? compare the order of the row with the orders a scribe knew), numerals or counters, initials of a known list (the row has seventeen places; the centre has four figures; think of what comes in fours, sevens, twelves and seventeens), a key phrase or a short sentence written one letter to a cell (then it is a small cryptogram: try Latin, Italian, German, Czech; the pairs may be digraphs or abbreviations), a table 'this letter for that letter' read off pair by pair, or leaked cleartext? Does reading the marks in order round the loop (ring 3 from its bar, the jump at v, ring 1 from its bar) give anything? Does ring 4 read as words when its single signs are joined, and where would the breaks fall? For every guess: the table, what comes out, and what it gives on a part you did not build it on (if you built on ring 3, read ring 1, ring 4 and the sign column of the leaf with the same table).`,
  },
  {
    key: 'pravidla',
    task: `YOUR LENS (key 'pravidla'): THE PAIRS AS REWRITE RULES, APPLIED TO WORDS THROUGH A SET WHEEL. This is the lens closest to what he said. Take each group of marks as a rule and try the meanings a person has in mind when writing two letters side by side before a word: 'for X write Y', 'X and Y are one and may be swapped', 'X at the start and Y at the end', 'take X and Y out', 'the word that follows shows the rule at work', a rule that stays switched on until the next group as one goes round the ring. Take words apart into the signs the wheel has as single items (o y d l k r t sh s p m f; aiin, ain, air, aiir, ar as one sign each; a gallows set in a bench split into its parts). e, ch, q, a alone, n and the strokes i are NOT single items on the wheel: decide what each of them is (a filler, a counter, half of a sign, a mark of where the word begins) and put the decision in the table. Then do three things. (1) His example: take pdaiin of line f66r.50 and then the other words of lines 50 and 51; set the wheel (start with the position of known item 7 for block rary, inner disc turned 107.8 degrees clockwise by the angles in pack.json; you may try others but say which and why), look every sign up (ring 4 to the row over it, the row to ring 4 under it, and either way with your rewrite rules applied before or after), write down the string that comes out for each word, and look at it as a text: which letters come out often, which never, do words repeat, does it alternate like a language, what could it be. (2) The crib of known item 1: ring 3's own words against the same words as line 50 and line 63 write them. The leaf writes ey as edy, f as p, one e as two, sh as ch, puts p-, yp-, shol- before and -or, -ls after, and has whole words in between. Are these differences the pairs of the rings? Which pair gives which difference? Does a rule that explains one copied word predict the next? (3) The rings themselves: going round ring 3 and then ring 1 with the rules switched on in the order they stand, do the words after a group become more alike, or equal to words elsewhere on the wheel, or readable, when the rule of the group is undone?`,
  },
  {
    key: 'veta',
    task: `YOUR LENS (key 'veta'): THE WORDS AROUND THE PAIRS AS A SENTENCE OF INSTRUCTIONS. RemoteFox reads daiin otey ofchey shes [o][d] okeeod [l][o] lkeeol as 'a few words that say what to do, then two examples'. Work at the level of words. Which words of the two rings are instruction (stand before groups, come back: daiin twice and aiin, otey in both rings, dal three times, okal okal, kedar / dkedar / rkedam, sos / soeos, okey / okeey / okees) and which are examples (stand right after a group, or are words the rest of the book never writes: the wheel page lists them in the chapter 'Slova kola: ktera jsou jen tady a ktera i jinde')? What does the book do with the same words: where do they stand in lines and paragraphs, what stands next to them, which of them open things? daiin opens ring 3 and both copies on the leaf; dairal stands outside the wheel over the start. How did people of the 15th century word the instructions on a cipher aid, a nomenclator or a volvelle (Alberti's De cifris is summarised in the working page; think of the formulas 'pro a pone b', 'a significat b', 'incipe ab ...', 'verte rotam ...', 'exemplum', and of their vernacular forms), how long are such instructions, where on the object do they stand, and where does the example come? Propose what each quarter of ring 3 and of ring 1 says: a gloss word by word, in the language you assume, with the rule that the gloss of a word is one table entry and holds wherever that word stands, on the wheel, on leaf f66r and in the book. Show the sentences your glosses give at three places you did not build on: the two lines of the leaf that copy the ring, and two ordinary paragraphs of the book where several of these words stand together. Also say what the eight inscriptions of the centre and the word dairal would be in your reading.`,
  },
]

const REPORT = {
  type: 'object',
  properties: {
    lens: { type: 'string' },
    step_on_pdaiin: { type: 'string', description: 'Your best procedure shown on the word pdaiin of line f66r.50, step by step: how the wheel is set, how the word is taken apart, where each sign is looked up, what comes out.' },
    proposals: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          title: { type: 'string' },
          table: { type: 'string', description: 'The whole table: sign, group or word > what it becomes or means.' },
          steps: { type: 'string' },
          built_on: { type: 'string' },
          reads: { type: 'string', description: 'Exactly what comes out on the part it was built on.' },
          unseen_parts: { type: 'string' },
          unseen_reads: { type: 'string', description: 'Exactly what comes out on the unseen parts, readable or not.' },
          free_choices: { type: 'integer' },
          signs_explained: { type: 'integer' },
          language: { type: 'string' },
          what_it_could_be: { type: 'string' },
          confidence: { type: 'number', description: '0 to 1: that this reading is real and not made by the free choices.' },
          how_to_kill: { type: 'string' },
        },
        required: ['title', 'table', 'steps', 'built_on', 'reads', 'unseen_parts', 'unseen_reads', 'free_choices', 'signs_explained', 'what_it_could_be', 'confidence', 'how_to_kill'],
      },
    },
    what_the_letters_are: { type: 'string', description: 'Your plain answer to his question: which letters stand there, and what can it be.' },
    nothing_readable: { type: 'boolean' },
    observations: { type: 'array', items: { type: 'string' } },
    scan_observations: { type: 'array', items: { type: 'string' } },
    files: { type: 'array', items: { type: 'string' } },
  },
  required: ['lens', 'step_on_pdaiin', 'proposals', 'what_the_letters_are', 'nothing_readable', 'observations', 'files'],
}

const VERDICT = {
  type: 'object',
  properties: {
    title: { type: 'string' },
    survives: { type: 'boolean' },
    recomputed: { type: 'string', description: 'What came out when you applied the table and steps yourself, on the built-on part, on the named unseen parts and on one more part of your own choice.' },
    free_choices_recount: { type: 'integer' },
    control: { type: 'string', description: 'The same kind of reading built with the same freedom on a text that cannot mean it, and how well it read.' },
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
      agent(`You are checking a reading of the wheel on leaf f57v of the Voynich manuscript that another reader proposed. Your job is to break it. Readings of this book die of one illness: with enough free choices anything reads. Assume this one has it until shown otherwise.

${DATA}

${KNOWN}

THE PROPOSAL (from the reader with the lens '${lens.key}'):
${JSON.stringify(proposal, null, 1)}

The reader's files are in ${SCRATCH}/cteni_${lens.key}/.

DO THREE THINGS.
 1. Apply its table and its steps yourself, mechanically (write the few lines of Python that do it), to the part it was built on, to the unseen parts it names and to one more part that you choose (another quarter of a ring, another line of f66r, a paragraph of an ordinary page of the book). Does the same come out as claimed? Is what comes out on your own part of the same quality?
 2. Recount the free choices: every table entry, every abbreviation, every 'here it is read backwards', every choice of which copy of a sign or which setting, every word break. Set them against the number of signs the reading accounts for.
 3. Control: build a reading of the same kind, with the same freedom and about the same effort, on a text that cannot mean it: the same ring with its marks dealt anew among the gaps between its words, the same words in shuffled order, or a stretch of another page of the book. If the control reads about as well, the proposal is refuted.
Default to survives = false unless the reading clearly stands on parts it was not built on and the control clearly fails. Say what, if anything, is left standing (an observation can survive when the reading does not).

Write only inside ${SCRATCH}/overeni_cteni_${lens.key}_${number + 1}/ (make it). Change nothing in the repository, no commits, no network. Python from ${REPO}/data as: PYTHONPATH=../scripts uv run --project .. python <your script>. Raspberry Pi 5 with other jobs running: no process pools, nothing longer than about three minutes.`,
        { label: `overeni:${lens.key}:${number + 1}`, phase: 'Overeni', schema: VERDICT })
    ))
    return { lens: lens.key, report, verdicts: verdicts.filter(Boolean) }
  },
)

return { readers: results.filter(Boolean) }
