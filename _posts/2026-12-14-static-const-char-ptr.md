---
layout: post
title: "PSA: `static const char *kFoo`"
date: 2026-12-14 00:01:00 +0000
tags:
  antipatterns
  c++-learner-track
  constexpr
  naming
  pitfalls
  training
excerpt: |
  A codebase I work on defines a lot of per-file constants
  like this (using the [prefix-`k` convention](https://stackoverflow.com/questions/1230854/objective-c-why-do-constants-start-with-k)
  to emphasize that these values are fixed constants):

      static const size_t kMaxAllHeaders = 65535;
      static const char *kTEHeader = "Transfer-Encoding";
      static const char *kUAHeader = "User-Agent";

  Do you see the problem?
---

A codebase I work on defines a lot of per-file constants
like this (using the [prefix-`k` convention](https://stackoverflow.com/questions/1230854/objective-c-why-do-constants-start-with-k)
to emphasize that these values are fixed constants):

    static const size_t kMaxAllHeaders = 65535;
    static const char *kTEHeader = "Transfer-Encoding";
    static const char *kUAHeader = "User-Agent";

Do you see the problem? — Well, which problem? It turns out there are several.

First of all, when we're defining "constants" that we intend to be known
and optimized at compile time, we should always prefer `constexpr` over
plain `const`. `constexpr` enforces that the initializer is evaluated at
compile time. `const`, in contrast, merely enforces that the variable's value
doesn't change _after_ initialization (but still permits initialization to
happen at runtime). So we should change these all to `constexpr`. ...And then we
expose the real problem!

    static constexpr size_t kMaxAllHeaders = 65535;  // OK
    static constexpr char *kUAHeader = "User-Agent"; // error

This line doesn't compile! That's because its `const` wasn't defining a constant
to begin with. It was defining a `const char*`: a pointer to some chars which
I promise not to modify. The _pointer itself_ was never const-qualified!
What the programmer probably thought he was writing was:

    static const char *const kUAHeader = "User-Agent"; // OK, but suboptimal

The first `const` on this line says that the chars are const. The
second `const` (between the `*` and the name `kUAHeader`) says that
the pointer is const, which is to say that `kUAHeader` is const.

> As I say in my [training classes](/blog/training/), you can read the `const` in either
> direction, backwards or forwards. `char *const p` means that the `char *`
> is const, i.e. that `p` is const. `char const *p` means that the `char`
> is const, i.e. that `*p` is const. Read backwards from the `const`
> or forwards: it works either way.

So our original line, `static const char *kUAHeader`, was defining a
_mutable_ global variable of type `const char*`, pointing to a string literal
(which is an array of const char). When we changed it to
`static constexpr char *kUAHeader`, it became a constexpr global variable
(which is always const-qualified, by definition) of type `char*`: a constant pointer,
pointing to mutable characters. But such a pointer can't point to a string literal
(which is an array of _const_ characters). So we get an error until we change
it to

    static constexpr const char *kUAHeader = "User-Agent"; // OK, but suboptimal

This is morally equivalent to our old code, just with more immutability.
But there's a second problem with our old code, which is revealed by the jangling
`constexpr const` phrase above. Here we have a pointer to a string; both the pointer
and the string are immutable. But we don't actually care about having a pointer
at all! That's eight bytes of wasted space.

![](/blog/images/2026-12-14-static-const.png)

All we care about is that we have a name (`kUAHeader`) for the const array of chars
itself. So what we should write is:

    static constexpr char kUAHeader[] = "User-Agent"; // OK, optimal

This fixes the original bug (that `kUAHeader` was accidentally modifiable),
enforces static initialization (by using `constexpr` instead of `const`),
and saves eight bytes of static data compared to the original version.

---

See also:

* ["Arrays aren't pointers"](/blog/2020/11/25/arrays-arent-pointers/) (2020-11-25)
