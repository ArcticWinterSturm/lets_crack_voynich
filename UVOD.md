# The Voynich manuscript: an introduction

The Voynich manuscript is a book from around 1404–1438 (radiocarbon dating of the parchment), roughly 240 pages in a script that nobody has read. It has drawings of plants, stars, bathing women and circular diagrams, and about 35 thousand words of text that looks like a language, a cipher and nonsense all at once and fits none of them exactly. More in [the Manuscript](RUKOPIS.md).

## What we do here

This is the working desk of RemoteFox's project, at which AI agents (Claude) work with him. It began in October 2026 and the goal is simple: find out how the text came to be and, if possible, read it.

The working hypothesis is that the text is a cipher written by hand, by a person without a computer, and that it comes with an aid drawn right in the book: the wheel on folio f57v with four rings and a row of seventeen marks repeated four times. According to it the wheel does not produce the words; it is a tool with which the scribe converted plaintext. So the question is not "is it a cipher?" but "how was it enciphered with this?". It is a hypothesis, not a certainty, and the whole site is built so that it can be refuted.

## How

- **We read the manuscript carefully.** The standard EVA transcription has many errors, and signs that are really one sign or a variant of another. We work with a normalized EVA that we call the [wheel alphabet](remotefox/remotefox_abeceda.md); where a reading is uncertain, all the possibilities are carried along. Parts of the book RemoteFox read himself from the scans.
- **We measure what the text does.** Statistics of signs, words, seams between words, lines and pages, compared with hundreds of period texts in various languages and with manufactured ciphers. What of it holds is in the [Properties](VLASTNOSTI.md) and in the [Facts](docs/FAKTA.md).
- **We try procedures.** Every hypothesis about how the wheel was used for writing is rewritten as a program, and the program is run on the text, often by brute force over hundreds of thousands of variants on several computers at once ([how it works](docs/distributed/system.md)).
- **We check ourselves.** Every measurement has a prediction and a check written in advance: the same procedure must find a known text that we hide in the data ourselves, and must fail on a shuffled text. A result without a passed check does not count. We record negative results as carefully as positive ones.

## Where we are

The text has not been read yet. But in a month of work a number of paths were ruled out (simple letter substitution, a codebook, a key period, many machines) and what the cipher must do has narrowed: words do not follow one another, there is a strong "seam" between words, the word structure is rigid. What is running now and where we are heading: [Where we are heading](docs/smer.md) and [What is new](ZMENY.md).

## How to read this site

Recommended order:

1. [The Manuscript](RUKOPIS.md): what it is, where it came from, the script and the transcription.
2. [Why the Voynich Manuscript Isn't Random Medieval Gibberish](NOT_A_HOAX.md): why nobody "winged" 35,000 words out of their head, in plain numbers and pictures.
3. [What is odd about the manuscript](DIVNE.md): why it fits neither a language nor the known ciphers.
4. [Properties](VLASTNOSTI.md): what the text does and does not do, in human terms on one page.
5. [Facts](docs/FAKTA.md): measured results with numbers and checks.
6. [Hypotheses](docs/HYPOTEZY.md) and [RemoteFox's theory](remotefox/remotefox_teorie.md): what it may be and what it can no longer be.
7. [Folio f57v as a Cipher Machine](remotefox/remotefox_f57v_cipher_machine.md) and [Analysis of the wheel](remotefox/remotefox_analyza_kola.md): the wheel on f57v as a practical encryption aid and sign by sign.
8. [What is new](ZMENY.md): results by date.

In the menu on the left, the group "Distributed analysis" holds how we measure and how the computations run, including the families of experiments. The group "RemoteFox analysis" holds his own work: the theory, the analysis of the wheel, the alphabet and the reading of pages. The code and data are in the [repository on GitHub](https://github.com/Bystroushaak/lets_crack_voynich). Discussion is on Reddit in [r/LetsCrackVoynich](https://www.reddit.com/r/LetsCrackVoynich/).
