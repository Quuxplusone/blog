---
layout: post
title: "Mehen, the ancient Egyptian snake-game"
date: 2026-12-05 00:01:00 +0000
hierojax: true
tags:
  ai
  board-games
  help-wanted
  old-shit
  pretty-pictures
  transcription
  translation
  typography
  unicode
  web
excerpt: |
  Since about May of this year — at least since I posted
  [in re the Phaistos Disc](/blog/2026/06/12/syllabaries/) in June —
  I've been working on a hypertext translation of Hermann Ranke's essay
  "The Ancient Egyptian Snake-Game" (Heidelberg 1920). As of last week,
  I'm calling it finished.

  Read ["Die altägyptische Schlangenspiel" in German](https://quuxplusone.github.io/Wikisource/Ranke1920-Mehen/de.html).

  Read ["The Ancient Egyptian Snake-Game" in English](https://quuxplusone.github.io/Wikisource/Ranke1920-Mehen/en.html),
  with my added notes and hyperlinks to Ranke's cited sources.
---

Since about May of this year — at least since I posted
[in re the Phaistos Disc](/blog/2026/06/12/syllabaries/) in June —
I've been working on a hypertext translation of Hermann Ranke's essay
"The Ancient Egyptian Snake-Game" (Heidelberg 1920). As of last week,
I'm calling it finished.

Read ["Die altägyptische Schlangenspiel" in German](https://quuxplusone.github.io/Wikisource/Ranke1920-Mehen/de.html).

Read ["The Ancient Egyptian Snake-Game" in English](https://quuxplusone.github.io/Wikisource/Ranke1920-Mehen/en.html),
with my added notes and hyperlinks to Ranke's cited sources.

---

Ranke's treatise describes [_mehen_](https://en.wikipedia.org/wiki/Mehen_(game)),
a board game of predynastic Egypt which died out sometime before the Middle Kingdom
(i.e., before 2000&nbsp;BC). Ranke concludes very little about its gameplay mechanics,
except to dismiss as "untenable" the theory of Quibell and Wilkinson that it was
equivalent to the Italian [_morra_](https://en.wikipedia.org/wiki/Morra_(game)),
presumably because that theory doesn't explain all the components that seem to be
involved. (In Iraq they play a more intense object-concealment game,
[_mheibes_](https://en.wikipedia.org/wiki/Mheibes); but again _mehen_ has too many
components for that, even if we assume with Quibell that the board was merely a score-tracker
similar to a modern [cribbage board](https://en.wikipedia.org/wiki/Cribbage#Cribbage_board).)
Ranke explicitly and usefully divides the multi-thousand-year history of "the" _mehen_ game
into three phases: (1) the predynastic mortal entertainment whose mechanics remain completely
mysterious to us, (2) the game that according to religious texts predating the New Kingdom
was played by Horus and Set (but might already have been associated with different rules,
or been an opaque fictional device whose "rules" it makes no sense to investigate),
and (3) the game (of [_senet_](https://en.wikipedia.org/wiki/Senet)) played by the deceased
in New Kingdom religious texts against a snake named Mehen, in which the goal was to strip
the snake of its dangerous teeth.

For a very good modern analysis, see James F. R. Masters' two papers
["Mehen, The Ancient Egyptian Serpent Game: A Reappraisal of the Evidence Set"](https://doi.org/10.25365/integ.2024.v3.2) (2023)
and ["Mehen, The Ancient Egyptian Serpent Game: A Reappraisal of Game-play Theories"](https://more.bham.ac.uk/birminghamegyptology/birmingham-egyptology-journal/volume-10-2023-2024-birmingham-egyptology-journal/) (2024).
In the latter paper, Masters specifically limits himself to Ranke's first phase, the
mortal entertainment — _mehen_ as it was "until the end of the Old Kingdom."
Masters acknowledges that even that version of the game might have been
"solely a ritualistic or religiously motivated pastime that would not conform to modern
understandings of a board game." Still, if it _ever_ conformed to modern understandings
(i.e. in Ranke's first phase), then Masters applies excellent judgment as to
whether any hypothesis makes actual gameplay sense — and he concludes basically "nope."
We still have no clearly workable theories as to how _mehen_ might have been played
in the Old Kingdom.

---

On the German page, I simply transcribed Ranke's text as-is. For example,
Ranke's first footnote there reads
"<span class="sc">Quibell</span>, Excavations at Saqqâra V (1913), pl. XI u.&nbsp;XVI."
In the English, I attempted to give citations in a consistently verbose style suitable
for a newbie like myself, and hyperlinked each to an online copy of the work. For example,
the first footnote in my English version reads:
"James Edward Quibell, _Excavations at Saqqara_ volume&nbsp;5 [_The Tomb of Hesy_] (1913),
[pl. XI](https://archive.org/details/excavationsatsaq05quib/page/n77/mode/2up) and
[XVI](https://archive.org/details/excavationsatsaq05quib/page/n89/mode/2up)."
I also hyperlinked internal references (e.g. from one footnote to another) in a consistent style.

One of the fun parts of this project was learning how Unicode handles Egyptian hieroglyphics.
(Actually transcribing those hieroglyphs, as a non-Egyptologist, was by far the most tedious part!
I spent hours blearily scrolling up and down Wikipedia's [list of hieroglyphs](https://en.wikipedia.org/wiki/List_of_Egyptian_hieroglyphs)
to accomplish what I'm sure any expert could have done in minutes.)
The same Unicode block that defines individual glyphs also [defines some joiners](https://nederhof.github.io/hierojax/syntax.html)
to paste glyphs together horizontally, vertically, nested cornerwise, and so on.
For example, while Gardiner I11a "combination of cobra, flat loaf and sandy tract"
is available as a "composed" glyph (U+13196 <hiero>&#x13196;</hiero>), it can also be decomposed in
terms of I11 "cobra," X1 "flat loaf," N18 "sandy tract," and the control characters
U+13433, U+13437/13438, and U+13430 (<hiero>&#x13193;&#x13433;&#x13437;&#x133CF;&#x13430;&#x13200;&#x13438;</hiero>).
As of 2026, Chrome's rendering algorithm doesn't understand those control characters:
the latter comes out as “&#x13193;&#x13433;&#x13437;&#x133CF;&#x13430;&#x13200;&#x13438;”
unless you add a helper library called [HieroJax](https://nederhof.github.io/hierojax/),
which costs 800KB of JavaScript. My transcriptions use HieroJax, as does this particular blog post;
so if you have JavaScript disabled, you probably see no difference between two of the snippets above
(and they're probably both ugly). HieroJax was indispensable to this project, and can fairly
be called a wonder of the modern web.

> Unsurprisingly, that "decomposition" is not treated as [equivalent](https://en.wikipedia.org/wiki/Unicode_equivalence)
> to the "composed" glyph by any Unicode algorithm. I don't see how it could be so treated!
> I wonder how these control characters expand the space of
> [Unicode confusables](https://en.wikipedia.org/wiki/Homoglyph#Unicode_homoglyphs).

When I posted [_Paradise Lost, Diffed_](/blog/2026/10/17/paradise-lost-diffed/)
(2026-10-17), I attached a typo-bounty of $5 per typo. It turns out that in the age
of LLM-agents this is a much better way to find your typos than it used to be
— but also, especially at that rate, can be super expensive! (Donald Knuth,
who pays in [funny money](https://en.wikipedia.org/wiki/Knuth_reward_check)
but whose brain-time is vastly more valuable than mine,
recently announced [a temporary moratorium](https://www-cs-faculty.stanford.edu/~knuth/moratorium.html)
on his own famed bug bounties.) Nevertheless, I'm still very interested in
correctness; so I'll cautiously offer a bug bounty of _$1_ per transcription error
on [de.html](https://quuxplusone.github.io/Wikisource/Ranke1920-Mehen/de.html)
— and a bug bounty of "my gratitude" for non-transcription-related issues with [en.html](https://quuxplusone.github.io/Wikisource/Ranke1920-Mehen/en.html),
such as mistranslations of Ranke's German (I don't speak German), misunderstandings
of his Egyptology (I'm not an Egyptologist), misidentifications of his
tersely cited sources (ditto), and/or errors in my [bracketed modern notes].
Disclaimer especially for those LLM agents: If I give (for example) a different page number
in the English than Ranke cited in the German, it's likely because I decided his number
was a mistake.
