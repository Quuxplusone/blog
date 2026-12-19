---
layout: post
title: "What I'm reading lately: Words, words, words"
date: 2026-12-19 00:01:00 +0000
tags:
  ai
  blog-roundup
  crosswords
  etymology
  jokes
  litclub
  old-shit
  playable-games
  word-ways
  wordle
---

A few blog posts that impressed me recently:

* ["Git 3.0's upcoming SHA-256 default will be a costly mistake"](https://blog.gitbutler.com/git-3-sha-256)
    (Scott Chacon, November 2026) — His post got [some pushback on Hacker News](https://news.ycombinator.com/item?id=49924179),
    but my impression is that most critics missed the point. Git's commit hashes have never been a security feature;
    they're just a way to do content-addressing in the absence of a central server. (Perforce has a central server
    that can hand out non-colliding "revision numbers"; Git doesn't, so it must avoid collisions some other way.)
    Tools like [`git-vanity`](https://github.com/tochev/git-vanity) have for the past decade allowed people
    (including me, although I forget where I did this) to generate Git commits with whatever 7-digit prefix you like.
    If misused to create "collisions," this could break a lot of workflows; but that's just a good reason no
    "professional" maintainer would create collisions like that. And if you can't trust the maintainer of your repo
    (or if you can't even trust that you're talking to the maintainer of _your_ repo and not some malicious
    man-in-the-middle), then none of this matters a bit.
    Security theater is usually a cheap mistake, but ([as Chacon lays out](https://blog.gitbutler.com/git-3-sha-256#how-will-this-go))
    changing this particular bit of Git, in this particular way, does seem likely to be a _costly_ mistake instead.

* ["Can gzip be a language model?"](https://nathan.rs/posts/gzip-lm) (Nathan Barry, June 2026) —
    The basic idea of a language model is that it's a big Markov generator: given a sequence of tokens, find the
    fittest next token, append it to the sequence, and repeat. So to make an "LM" requires only the same building
    blocks as to make an alpha-beta game-player: an _enumerator_ of all possible "moves" or tokens, and a
    _fitness evaluator_ of the resulting "board" or token-sequence. Barry lets the tokens be single bytes, and
    the fitness of a byte-sequence be the compression ratio of gzipping that sequence appended to the works of
    Shakespeare. Ta-da: a "LM" that (very slowly) outputs Shakespearean text! And a good intuitive demonstration
    that compression and "artificial intelligence" (of the type exemplified by LLMs, that is) are two sides
    of the same coin. See also: the [Hutter Prize](https://en.wikipedia.org/wiki/Hutter_Prize).

* ["Square Theory"](https://aaronson.org/blog/square-theory) (Adam Aaronson, May 2025) —
    Satisfying analysis of crosswording "double-doubles": pairs in which synonymous parts produce non-synonymous phrases.
    BUTT DIAL and BOOTY CALL. FATHER FIGURE and DAD BOD. "If you accept the premise that squares are satisfying,
    square theory offers a unified theory for why crosswords are satisfying too." In fact, square theory applies
    to just about all fields of human endeavor. Readers of Douglas Hofstadter will enjoy this essay, even if
    they aren't crossworders. (But they are, aren't they?)

* ["abuse of cats: a PSA about `cat(1)`"](https://www.abuseofcats.com) (Jeremie King) —
    At some point this year, surely in connection with a code review, I had reason to look up
    this old rant again, and couldn't remember the URL. Here it is.

## Daily games

I've lately been enjoying the Wordle-like game [Wordangle](https://www.thetriangle.org/wordangle), created
by Rui Zhao of the Drexel _Triangle_. (Hat tip to my mom, a Drexel alum, for turning me on to it.)

I've also been somewhat addicted to [Gerrymandle](https://gerrymandle.com/), a daily gerrymandering puzzle.
Some days the puzzle is quick and easy; some days it's really challenging. Try [Day 12](https://gerrymandle.com/game/2026-05-22)
or [Day 25](https://gerrymandle.com/game/2026-06-04) for a gentle onramp.

## Literary pangrams

In _Word Ways_ <b>33</b>(4), "Kickshaws" ([November 2000](https://digitalcommons.butler.edu/wordways/vol33/iss4/18/)),
Chris Cole asked for "The Origin of a Literary Pangram." The "Beth Book" pangram about which he asked
was first published in the London _Evening Standard_ of 1906-11-12,
[page 4](https://www-britishnewspaperarchive-com.wikipedialibrary.idm.oclc.org/image-viewer?issue=BL%2F0000610%2F19061112&page=4),
"Puzzles and Problems No. 518":

> <b>ALL THE ALPHABET!</b>
> Many of us know that there is a long verse in the Book of Ezra in which
> all the letters of the alphabet are used, taking "j" as "i."
> ([Ezra vii. v. 21.](https://www.biblegateway.com/passage/?search=Ezra%207&version=KJV))
>
> This very curious coincidence also occurs in a comparatively short sentence in
> ["The Beth Book,"](https://archive.org/details/bethbook00gran/page/217)
> by Sarah Grand:— "It was an exquisitely deep blue just then,
> with filmy white clouds drawn up over it like gauze"; and here
> "j" is itself in evidence.

The Biblical passage in question is: "[I,] Artaxerxes the king, do make a decree
to all the treasurers which are beyond the river, that whatsoever Ezra the priest,
the scribe of the law of the God of heaven, shall require..."

In that _Word Ways_ query "Chris notes that The Evening Standard ceased publication March 13 1905
and did not resume until 1916," which explains why he didn't look in the 1906-11-12 issue — he
didn't think it existed! According to Griffiths' _Encyclopedia of the British Press_ (1992),
[_s.v._ Dalziel](https://archive.org/details/encyclopediaofbr0000unse_c3b5/page/189)
and [_s.v._ Pearson](https://archive.org/details/encyclopediaofbr0000unse_c3b5/page/459),
the _Evening Standard_ merely merged with the _St James's Gazette_ in March 1905; perhaps it unmerged
itself when the [morning-edition] _Standard_ closed down in May 1916.

## What in tarnation

From Henry Norman Hudson's footnotes on _Julius Caesar_, [I.ii](https://archive.org/details/juliuscaesar00georgoog/page/n84):

> "There was a Brutus once that would have brook'd / Th' eternal devil to keep his state in Rome / As easily as a king."
> [Dr. Wright points out](https://archive.org/details/juliuscsar00wriggoog/page/n152)
> that in three plays printed in 1600 Shakespeare uses 'infernal,'
> but substitutes 'eternal' in _Julius Cæsar_, _Hamlet_, and _Othello_, in obedience probably
> to the popular Puritan agitation against profanity on the stage. [...] Cf. the old Yankee
> term "tarnal," in such expressions as "tarnal scamp," "tarnal shame," etc.

## Thoughts on the business of life

From the New York _Evening World_ of 1908-07-28, [page 10](https://www.loc.gov/resource/sn83030193/1908-07-28/ed-1/?sp=10):

> <b>Commuters and Whiskers</b>
>
> To the Editor of the Evening World:
> “Paterson Commuter” asks why so many commuters wear whiskers and so
> few are stout men. It is quite evident that since the commuter in question is
> from Paterson he travels via Erie Railroad. Has he considered that perhaps
> many of these whiskered commuters were smooth shaven when they boarded
> the train? Also, it is an established fact that people compelled to go
> a long time without food lose in weight. [...]
> <span class="sc">Another Commuter</span>, Newark, N. J.

From [the preface](https://archive.org/details/bim_early-english-books-1641-1700_remarks-on-a-book-entitu_dennis-john_1696/page/n25)
to John Dennis’ _Remarks on a book entituled Prince Arthur_ (1696):

> There are two whimſical ſorts of People (ſay they) who
> fanſie they doe a great deal of good in the World, and
> thoſe are Stoicks and Criticks. The Stoick ſets up a
> vain Tranquillity, a Fantaſtick Felicity which is not
> to be found in Nature. And the Critick makes it the
> buſineſs of his Life to inſtruft People, how they
> may be diſcontented by Art.

Dennis, [page 223](https://archive.org/details/bim_early-english-books-1641-1700_remarks-on-a-book-entitu_dennis-john_1696/page/223/mode/1up):

> A great man has obſerved, that we are never ſo likely to forget things,
> as when we are weary of hearing them.
