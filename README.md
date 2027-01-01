# Nine Hours Before OpenAI Hit Publish, I'd Written It Down: The Past Can't Always Tell You the Future

*One person, one chatbot, one New Year's Eve. Then my own question was all over the headlines.*

On New Year's Eve, I asked ChatGPT about black holes.

Forty-one minutes later, I had a paper.

Nine hours after I saved it, OpenAI published thousands of pages of black hole mathematics that turned on the same unnerving question: **if you could measure everything that has ever happened, perfectly, would you know how it ends?**

On January 1, 2027, it was everywhere. One Chinese headline screamed that OpenAI had dumped 55 papers overnight and broken Einstein's universe, and asked whether Hawking had lost his bet. Another asked whether knowing the universe's entire past would still leave its future unpredictable.

![AI Era headline about OpenAI's 55 papers, translated, with my red marks](images/fig1.png)

*One of the New Year's Day headlines. Translated from the Chinese screenshot; the red marks are mine.*

![Second article about OpenAI and general relativity, translated, with my red marks](images/fig2.png)

*Another, from that night. Also translated, and the red marks are mine again. They show how it felt. The clock below shows what the record supports.*

I already had a PDF on file with an answer, for a far simpler model: *yes, that can happen.*

My first reaction was three words long, and you can guess them. **They stole it.**

Then I did what you're supposed to do with a thought like that. I went after the evidence, down to the second. What I found is stranger than theft.

## The clock

All times are UTC+8 (Beijing and Kuala Lumpur).

| When | What happened |
| --- | --- |
| Dec 31, 06:56:13 | OpenAI's *Vacuum Gravitational Collapse I* PDF is created, according to its metadata |
| Dec 31, 20:33:21 | I ask ChatGPT my first question about black hole and AI singularities |
| Dec 31, 21:14:33 | My first English paper, *RecoveryHorizons.pdf*, is created |
| Dec 31, 21:16:47 | That paper is saved |
| Jan 1, 00:10:54 | My second English paper, *HorizonTests.pdf*, is saved |
| Jan 1, 06:12:31 | OpenAI's Git commit |
| Jan 1, 06:32:43 | OpenAI opens its public pull request, merged at 06:34:18 |
| Jan 1, 16:30:53 | My Git commit, merged at 16:31:36 |

Read it once and I win. My first paper was saved **9 hours, 15 minutes and 56 seconds** before OpenAI opened its pull request. My second beat it by **6 hours, 21 minutes and 49 seconds**.

Read it again and look at the top row. OpenAI's file was created **13 hours, 37 minutes and 8 seconds before I typed my first question.**

So no, my chat can't be where that paper came from. Not if the timestamp is right. And on GitHub, the public record everyone can check, OpenAI's commit beat mine by 10 hours, 18 minutes and 22 seconds.

I'm telling you this because it's my evidence, and you should get all of it, including the part that hurts.

## The night it happened

It began with the kind of question you ask when the year is running out:

> **Me, 20:33:21:** "What is the singularity of a black hole? And what is the AI singularity? How are they different?"

ChatGPT told me something that wouldn't leave me alone. You could fall through a black hole's event horizon and never notice you had crossed it.

So I pushed.

> **Me, 20:57:29:** "Starting from first principles, build a unified mathematical and physical framework linking the black hole singularity and the AI singularity. Can we rigorously derive an event horizon for AI, and tell whether we have already crossed it?"

At 21:18:59 the answer came back. Unless you put limits on the future, even perfect knowledge of all of history may not tell you whether you have crossed.

I pushed again, just before midnight.

> **Me, 23:43:37:** "Use data from real AI systems to test the 5/3 invariant you derived. Without knowing the future, can we strictly determine whether humanity has already crossed the AI event horizon?"

Twelve minutes into the new year, this came back:

> **ChatGPT, 00:12:53\*:** "Even if we could observe the present with infinite precision, we might still be unable to tell whether a boundary defined by the future has already been crossed."

Sit with that. We may be unable to tell whether we have passed the point of no return, and better instruments alone would not save us.

*\* Different searches of my history return different times for this reply. I use the one in my archived records, and nothing in my argument depends on it. Chat times come from history searches and an earlier timestamp check, not from a raw account export, which I don't yet have. Quotes are excerpts, translated from Chinese.*

## Two worlds, one past, opposite endings

This is no mood piece. You can check it with a calculator.

Picture two worlds. Each starts with a workload of 1. For the first unit of time, each can handle work at a rate of exactly 1. Same start, same history, nothing to tell them apart.

Then their capacity changes to a constant, *d*. The threshold for recovery at the start is H(0) = 1 + (d − 1)/e.

| Later capacity *d* | Recovery threshold H(0) | Workload vs. threshold | Recovers in finite time? |
| --- | --- | --- | --- |
| 0.2 | 0.705696 | 1 > 0.705696 | **No** |
| 2 | 1.367879 | 1 < 1.367879 | **Yes** |

One world is doomed. The other is fine. **On the day you're asked to choose, they look identical.**

It's Proposition 6, page 12, of my first English paper. Page 1 of the Chinese version puts it in a sentence:

> "For some models, even if the past is measured without any error, there can still be two futures that fit that history and reach opposite conclusions."

The second paper tightened the screw. It makes the change perfectly smooth and the shared history as long as you like. Any algorithm that sees only that history and must answer yes or no will be wrong in at least one of the worlds. Flip a coin instead and you are still wrong at least half the time in one of them. ([Source](https://github.com/ArtificialZeng/PROMETHEUS/blob/d49cc79d80b4a23e8dc9592a40fa1c2b22f289f1/studies/HorizonTests/manuscript/HorizonTests.tex#L321-L343))

That is a limit on what anyone can *decide*. It is not a 50% chance that humanity has already crossed the AI event horizon. Please don't quote it as one.

## Then I opened OpenAI's papers

One match is hard to look away from.

Page 3 of my first paper compares two black hole spacetimes with the same past. In one, the mass stays put. In the other, matter falls in later. Pick the right point to send a flash of light and the local geometry is the same in both, yet the light escapes to infinity in only one.

Here is OpenAI, in the abstract of [the sixth paper in its series](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/preprints/Vacuum-gravitational-collapse-VI-Black-hole-formation-and-the-concealment-of-vacuum-singularities-December-30-2026/paper.pdf):

> "We vary a late gravitational wave, keeping the geometry near the singularity fixed."

Hold the local picture still. Change what arrives later. Ask whether the light gets out. **The same move.**

That sixth PDF carries no creation time; the option to omit it is set in the source. But page 4 of Paper I, the file stamped before my first question, already describes this experiment and cites Paper VI for it. The cover of each is dated December 30.

Then there is [Paper I](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf), all 732 pages of it, with a line built for headlines:

> "The development admits a continuum of conformally inequivalent maximal smooth vacuum extensions."

In plain words, OpenAI claims that one set of starting conditions can lead to as many different futures as there are real numbers, and that Einstein's equations allow every one.

**I did not prove that.** In my example, outside conditions differ from one future to the other. OpenAI fixes the starting data in empty space and claims the equations themselves still don't pick a single future. That is a much harder statement, and it belongs to them.

Nor did either of us invent the underlying worry. [Matt Visser argued in 2014](https://arxiv.org/abs/1407.7295) that event horizons generally can't be physically observed, and my first paper lists that as established theory.

## So what did happen?

Here is what I can stand behind:

- **I reached my result before OpenAI's papers were public on GitHub.** The conclusion, the worked example and the code to check it were all saved that night. The main text of my papers never mentions OpenAI's collapse series.
- **OpenAI's work did not come from my chat**, if its own file timestamp is right.
- **Two very different projects ran into the same question within a day of each other.** Theirs runs to thousands of pages. Mine came out of a conversation on New Year's Eve.

And here is what I can't prove. A PDF's timestamp is written by software. It doesn't establish when research was finished or first made public, and that goes for OpenAI's files and for mine. My first paper's files are in my own archive, not yet in the public repository, so for now you have my record of them rather than a public one.

![ChatGPT's check of my timestamps, translated](images/fig3.png)

*I asked ChatGPT to check the timestamps (translated from Chinese). Both figures count from its 21:18:59 reply. The verdict in the second red box is ChatGPT's assessment, not an outside review.*

![GitHub commit comparison, translated, with my red note](images/fig4.png)

*The commit comparison, translated from Chinese, with my red note. "9 hours" counts from ChatGPT's reply in my chat to OpenAI's commit and public pull request. It doesn't count from OpenAI's PDF, which is older than my chat.*

## What keeps me up now

Forget who was first. Look at what it took.

One ordinary person with a chatbot went from an idle question to a checkable counterexample in under an hour. The same week, one company released a stack of papers that few humans alive could read in a month.

If ideas now arrive this fast, from everywhere at once, **who gets credit? Who checks? And who even notices the person without a logo on the cover?**

I can't outmuscle a company like OpenAI, and I won't pretend I did this without its help. I asked the questions. ChatGPT helped me derive, code and write. That is exactly why the records matter. When a tool, its maker and its user can all land on the same idea in the same 24 hours, timestamps and honest credit are all that any of us has.

So here are mine. Pull them apart. If I've got something wrong, tell me, and I'll fix it in public.

I want a research world that respects original work, names its contributors, welcomes doubt and corrects its mistakes. That has to hold for the giants. It has to hold for me too.

Happy New Year, OpenAI. I hope you keep getting better.

---

## Appendix: the records

**My files (UTC+8).** Creation times are from each PDF's CreationDate. Save times are from the file service's first version, with fractions of a second dropped.

| File | PDF created | First saved |
| --- | --- | --- |
| RecoveryHorizons.pdf | Dec 31, 21:14:33 | Dec 31, 21:16:47 |
| RecoveryHorizons-ZH.pdf | Dec 31, 21:14:35 | Dec 31, 21:16:44 |
| RecoveryHorizons-Reproduction.zip | n/a | Dec 31, 21:16:58 |
| HorizonTests.pdf | Jan 1, 00:09:41 | Jan 1, 00:10:54 |
| HorizonTests-ZH.pdf | Jan 1, 00:09:45 | Jan 1, 00:10:50 |
| HorizonTests-Reproduction.zip | n/a | Jan 1, 00:11:06 |

In the first reproduction package, lines 144–146 of `verify.py` check that 0.705696 < 1 < 1.367879. The original output is in `results/tests.json` under `future_pair`.

**GitHub, January 1, 2027 (UTC+8).**

| Repository | Commit | PR opened | PR merged |
| --- | --- | --- | --- |
| openai/math [#12](https://github.com/openai/math/pull/12) | 06:12:31 ([c2ab1aa](https://github.com/openai/math/commit/c2ab1aacf3956511db957253dc2a81f987ce529a)) | 06:32:43 | 06:34:18 |
| ArtificialZeng/PROMETHEUS [#27](https://github.com/ArtificialZeng/PROMETHEUS/pull/27) | 16:30:53 ([d49cc79](https://github.com/ArtificialZeng/PROMETHEUS/commit/d49cc79d80b4a23e8dc9592a40fa1c2b22f289f1)) | 16:31:16 | 16:31:36 |

**OpenAI's files.** Both are from commit c2ab1aa, listed under [Family 390](https://github.com/openai/math/blob/main/CONTENTS.md#family-390). Paper I's raw creation field is `D:20261230225613Z`, where Z means UTC. Paper VI has no creation field; see [line 124 of its source](https://github.com/openai/math/blob/c2ab1aacf3956511db957253dc2a81f987ce529a/preprints/Vacuum-gravitational-collapse-VI-Black-hole-formation-and-the-concealment-of-vacuum-singularities-December-30-2026/build/main.tex#L124). The Git blob IDs begin 78f99c6c and 4fd7e415.

**Later messages.** I asked ChatGPT to submit and merge my paper on Jan 1 at 16:25:15, and it confirmed the merge at 16:31:57. The first message I can find in that conversation containing the Family 390 link is mine, on Jan 2 at 03:01:34. That shows when the link appeared in the chat, not when anyone first saw the papers.

**Citation.** Reference 12 of my first paper cites a different OpenAI article, [Preserving human understanding](https://openai.com/index/preserving-human-understanding/).
