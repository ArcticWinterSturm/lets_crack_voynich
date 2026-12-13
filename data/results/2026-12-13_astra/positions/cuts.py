import qok_common as q
from box.wheel import two_discs
discs=two_discs.Discs.drawn()
words=set('qokeeody qokeody qokeedy qokedy qokain qokar qokeey qokeodair qokshy qokchdy'.split())
ways=q.ways_of(discs,q.Vocabulary(words))

for word in sorted(words):
    print(word,[(q.STEM_KINDS[w.stem_kind],q.KINDS[w.kind],w.skip) for w in ways.get(word,[]) if w.stem=='qok' and w.ring==4 and ''.join(discs.items(4)[w.inner])=='oteeody' and not w.slid and w.place==53 and w.turn==64])
