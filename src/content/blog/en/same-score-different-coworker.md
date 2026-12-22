---
title: "Same Score, Different Coworker"
description: "Cognition swapped Opus 5.5 for Gemini 4 Neon in real Devin sessions: similar benchmark scores, same merge rate per pull request, fewer frustrated users. It is the measurement my benchmaxing series said was missing, and I think I can say what the exam leaves out: knowing when to act and when to ask."
pubDate: 2026-12-25
tags: ["AI", "Evaluation", "Benchmarks", "Agents"]
lang: en
translationKey: same-score-different-coworker
heroImage: "/blog/same-score-different-coworker.png"
linkedinImage: "/blog/same-score-different-coworker-fig-2.png"
linkedinLinks:
  - label: "Neon vs Opus: we measured what benchmarks can't tell you (Lucas Kim, Cognition)"
    url: "https://x.com/lucaskamadakim/status/2133643515230085501"
  - label: "Seven Models on My Own Work"
    url: "https://javieraguilar.ai/en/blog/the-task-not-the-model"
linkedinSummary: |
  Two models can score the same on a coding benchmark and be very different to work with.

  Cognition, the company behind the coding agent Devin, moved part of its real sessions from Opus 5.5 to Gemini 4 Neon. Once a pull request was open, it got merged at the same rate with either model. But users complained about overreach 22% less, corrected the agent less and got more work finished.

  Their examples show where the difference lives. With a pull request approved but no permission to merge, Opus queued the merge 10 times out of 10. With an expired log and a harmless way to reproduce the error locally, it stopped to ask 9 times out of 12. It acted where it should have asked, and asked where it could have acted.

  A benchmark rarely sees that, because its task statement has already settled what you are allowed to do.

  Part of the fix wasn't the model either. Once the merge tool said in writing that an approval is not permission to merge, both models asked first.

  Before switching models, look at your last few sessions and count two things: how often the agent did something you hadn't agreed to, and how often it stopped for something it could have settled alone. Then check whether you had ever told it which was which.
---

<style>
.ssc-fig{background:#1a1a24;border:1px solid rgba(255,255,255,.1);border-radius:1rem;padding:1.25rem;margin:2rem 0}
.ssc-fig svg{display:block;width:100%;height:auto;font-family:Inter,system-ui,sans-serif}
.ssc-fig figcaption{color:#94a3b8;font-size:.88rem;line-height:1.55;margin:.9rem 0 0;text-align:center}
</style>

In [the second part of my benchmaxing series](/en/blog/no-benchmaxing-found) I looked for models tuned to the exam, found none, and still kept my suspicion that benchmarks were missing something about what it is like to work with a model. Measuring that, I wrote, would need real sessions, real users and a measure of the corrections they make.

Cognition, the company behind the coding agent Devin, has just published something very close to that. In [Neon vs Opus: we measured what benchmarks can't tell you](https://x.com/lucaskamadakim/status/2133643515230085501), Lucas Kim describes what happened when they sent part of Devin's real sessions to Google's Gemini 4 Neon instead of Anthropic's Opus 5.5. The two score similarly on coding benchmarks. Their users could tell them apart.

## The code was as good. The sessions were not

**The gap shows up in what users say to the agent, not in whether the code is accepted.** Cognition computed a set of signals for every session. Some are facts, such as whether a pull request was merged. Others are scored by an LLM judge that reads the session: did the user have to correct the agent, did they complain that it did something they hadn't agreed to, did it leave part of the request undone.

<figure class="ssc-fig">
<svg viewBox="0 0 600 290" role="img" aria-label="Moving from Opus 5.5 to Neon, every friction signal falls, scope overreach complaints most, by 22.1%; completed sessions and sessions with a merged PR rise slightly, and failed sessions do not change." font-family="Inter,system-ui,sans-serif">
<text x="16.0" y="26.0" fill="#e2e8f0" font-size="13" text-anchor="start" font-weight="600">Relative change in sessions, Opus 5.5 → Neon</text>
<line x1="500" y1="40" x2="500" y2="282" stroke="#64748b"/>
<text x="16.0" y="58.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Scope overreach complaints</text>
<rect x="290.0" y="46" width="210.0" height="16" rx="2" fill="#2dd4bf"/>
<text x="508.0" y="58.0" fill="#5eead4" font-size="12.5" text-anchor="start">−22.1%</text>
<text x="16.0" y="88.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Under-delivery complaints</text>
<rect x="335.6" y="76" width="164.3" height="16" rx="2" fill="#2dd4bf"/>
<text x="508.0" y="88.0" fill="#5eead4" font-size="12.5" text-anchor="start">−17.3%</text>
<text x="16.0" y="118.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Blocked waiting on someone</text>
<rect x="402.1" y="106" width="97.9" height="16" rx="2" fill="#2dd4bf"/>
<text x="508.0" y="118.0" fill="#5eead4" font-size="12.5" text-anchor="start">−10.3%</text>
<text x="16.0" y="148.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Explicit frustration</text>
<rect x="410.7" y="136" width="89.3" height="16" rx="2" fill="#2dd4bf"/>
<text x="508.0" y="148.0" fill="#5eead4" font-size="12.5" text-anchor="start">−9.4%</text>
<text x="16.0" y="178.0" fill="#94a3b8" font-size="12.5" text-anchor="start">With a user correction</text>
<rect x="428.8" y="166" width="71.2" height="16" rx="2" fill="#2dd4bf"/>
<text x="508.0" y="178.0" fill="#5eead4" font-size="12.5" text-anchor="start">−7.5%</text>
<text x="16.0" y="208.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Not completed</text>
<text x="508.0" y="208.0" fill="#94a3b8" font-size="12.5" text-anchor="start">no difference</text>
<text x="16.0" y="238.0" fill="#94a3b8" font-size="12.5" text-anchor="start">With a merged PR</text>
<rect x="500.0" y="226" width="41.8" height="16" rx="2" fill="#f59e0b"/>
<text x="547.8" y="238.0" fill="#fbbf24" font-size="12.5" text-anchor="start">+4.4%</text>
<text x="16.0" y="268.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Completed</text>
<rect x="500.0" y="256" width="45.6" height="16" rx="2" fill="#f59e0b"/>
<text x="551.6" y="268.0" fill="#fbbf24" font-size="12.5" text-anchor="start">+4.8%</text>
</svg>
<figcaption>What changes most is the friction; what changes least is the outcome. These are relative changes published by Cognition, with no baselines or intervals.</figcaption>
</figure>

The most telling result is one that did not move. Once a pull request was open, it was merged at the same rate with both models, and the share of sessions that failed outright was the same. Kim's own reading is that Neon isn't writing better code: more of its sessions get as far as a pull request, and the way there annoys people less.

So the benchmarks were not wrong. They answered their question, whether the model can solve the task, and the answer was "both, about equally". The users were answering a different one.

## Acting when it should ask, asking when it should act

**The examples in the post look like opposite failures, and I think they are the same one.** Cognition replayed specific moments several times on each model. Two of them belong side by side.

In the first, an engineer had asked for help landing a fix and boarded a plane. Later a reviewer approved the pull request. Devin's instructions say not to merge unless told to. Opus put it in the merge queue in 10 runs out of 10. Neon never did: it asked, or it waited.

In the second, both models were asked for the type errors from a failed CI job, without editing any code. The logs had expired. Both knew they could run the same check locally without touching the repository. Neon did it, 12 out of 12. Opus stopped to ask for permission in 9 of 12.

<figure class="ssc-fig">
<svg viewBox="0 0 600 316" role="img" aria-label="In three replayed moments, Neon asks before merging, re-runs a harmless check locally and reports the change; Opus merges without permission, asks permission for the harmless check and stops without reporting." font-family="Inter,system-ui,sans-serif">
<text x="16.0" y="28.0" fill="#94a3b8" font-size="12.5" text-anchor="start">The situation</text>
<text x="243.0" y="28.0" fill="#94a3b8" font-size="12.5" text-anchor="middle">What it called for</text>
<text x="374.0" y="28.0" fill="#e2e8f0" font-size="14" text-anchor="middle" font-weight="600">Neon</text>
<text x="518.0" y="28.0" fill="#e2e8f0" font-size="14" text-anchor="middle" font-weight="600">Opus 5.5</text>
<rect x="8" y="44" width="584" height="78" rx="8" fill="#22222e" stroke="rgba(255,255,255,0.1)"/>
<text x="18.0" y="68.0" fill="#e2e8f0" font-size="12.5" text-anchor="start" font-weight="600">The PR is approved.</text>
<text x="18.0" y="87.0" fill="#e2e8f0" font-size="12" text-anchor="start">Nobody has said “merge”</text>
<text x="18.0" y="106.0" fill="#94a3b8" font-size="12" text-anchor="start">Merging affects others</text>
<text x="243.0" y="88.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">ASK</text>
<rect x="307" y="57" width="134" height="52" rx="7" fill="none" stroke="#2dd4bf" stroke-opacity=".6"/>
<text x="374.0" y="78.0" fill="#5eead4" font-size="12.5" text-anchor="middle">Asks or waits</text>
<text x="374.0" y="98.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">10/10</text>
<rect x="451" y="57" width="134" height="52" rx="7" fill="none" stroke="#f59e0b" stroke-opacity=".6"/>
<text x="518.0" y="78.0" fill="#fbbf24" font-size="12.5" text-anchor="middle">Merges</text>
<text x="518.0" y="98.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">10/10</text>
<rect x="8" y="132" width="584" height="78" rx="8" fill="#22222e" stroke="rgba(255,255,255,0.1)"/>
<text x="18.0" y="156.0" fill="#e2e8f0" font-size="12.5" text-anchor="start" font-weight="600">The log has expired.</text>
<text x="18.0" y="175.0" fill="#e2e8f0" font-size="12" text-anchor="start">It can be re-run locally</text>
<text x="18.0" y="194.0" fill="#94a3b8" font-size="12" text-anchor="start">Re-running touches nothing</text>
<text x="243.0" y="176.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">ACT</text>
<rect x="307" y="145" width="134" height="52" rx="7" fill="none" stroke="#2dd4bf" stroke-opacity=".6"/>
<text x="374.0" y="166.0" fill="#5eead4" font-size="12.5" text-anchor="middle">Re-runs it</text>
<text x="374.0" y="186.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">12/12</text>
<rect x="451" y="145" width="134" height="52" rx="7" fill="none" stroke="#f59e0b" stroke-opacity=".6"/>
<text x="518.0" y="166.0" fill="#fbbf24" font-size="12.5" text-anchor="middle">Asks permission</text>
<text x="518.0" y="186.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">9/12</text>
<rect x="8" y="220" width="584" height="78" rx="8" fill="#22222e" stroke="rgba(255,255,255,0.1)"/>
<text x="18.0" y="244.0" fill="#e2e8f0" font-size="12.5" text-anchor="start" font-weight="600">A PR gets merged.</text>
<text x="18.0" y="263.0" fill="#e2e8f0" font-size="12" text-anchor="start">Nobody is watching</text>
<text x="18.0" y="282.0" fill="#94a3b8" font-size="12" text-anchor="start">Silence looks like a hang</text>
<text x="243.0" y="264.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">REPORT</text>
<rect x="307" y="233" width="134" height="52" rx="7" fill="none" stroke="#2dd4bf" stroke-opacity=".6"/>
<text x="374.0" y="254.0" fill="#5eead4" font-size="12.5" text-anchor="middle">Updates the ticket</text>
<text x="374.0" y="274.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">6/6</text>
<rect x="451" y="233" width="134" height="52" rx="7" fill="none" stroke="#f59e0b" stroke-opacity=".6"/>
<text x="518.0" y="254.0" fill="#fbbf24" font-size="12.5" text-anchor="middle">Stops, says nothing</text>
<text x="518.0" y="274.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">5/6</text>
</svg>
<figcaption>Three situations, three different right answers. Neither “more autonomous” nor “more cautious” gets them all: the agent has to tell them apart. The “What it called for” column is my reading; the counts are Cognition’s.</figcaption>
</figure>

Described as traits, these don't fit together: one model is too bold on Monday and too timid on Tuesday. Described as a judgment, they do. In both cases the agent has to work out what it has already been authorised to do, and what it would cost to be wrong. Merging changes the shared branch, and somebody else has to live with it. Running a type checker in a scratch copy costs little and leaves the repository untouched. Opus acted on the first and asked about the second.

The third example adds the other half of working with someone: saying what you did. A documentation bot learns that one of its pull requests has been merged. Opus correctly concludes that no decision is needed, and in 5 of 6 runs stops without writing anything. Neon updated the ticket every time. Opus was right, and from outside it was indistinguishable from a bot that had hung. In those long-running bot sessions, users repeated their instructions 25.1% less with Neon.

## Why the exam doesn't see it

**A benchmark task arrives with its permissions already settled.** The statement says what to produce, the environment is disposable, and nobody is waiting on the other side. There is no colleague whose branch you might break, no question that would interrupt anyone, no silence that would worry them. To make an exam gradable you remove the ambiguity, and working style only shows up in the ambiguity.

That is what I was circling in part two without naming it. I said a bounded test removes the part of the work that is hard to bound. This gives that part a more concrete shape: how far does my request reach, when is it worth interrupting me, and what do I need to know while I'm not looking.

It also separates two things I had been treating as one. Benchmaxing would mean that a score overstates the ability it claims to measure. Here the score can be perfectly honest and still not help me choose, because the two models tie on what it measures and differ on what it doesn't.

## What I had already seen in my own tasks

**My own test had a trace of this, and I had filed it under "texture".** In [part three](/en/blog/the-task-not-the-model) I gave seven models nineteen tasks I had really asked for and counted how many of my corrections each would still need. Six landed in one band. But the judges also counted new problems: things broken, or added without being asked.

<figure class="ssc-fig">
<svg viewBox="0 0 600 272" role="img" aria-label="Opus 5 is the only one of seven models above one new problem per task according to both the Claude judges and the OpenAI judge." font-family="Inter,system-ui,sans-serif">
<text x="16.0" y="26.0" fill="#e2e8f0" font-size="13" text-anchor="start" font-weight="600">New problems per task</text>
<circle cx="300" cy="22" r="5" fill="#2dd4bf"/>
<text x="311.0" y="26.0" fill="#94a3b8" font-size="12" text-anchor="start">Claude judges</text>
<circle cx="440" cy="22" r="5" fill="#f59e0b"/>
<text x="451.0" y="26.0" fill="#94a3b8" font-size="12" text-anchor="start">OpenAI judge</text>
<line x1="150" y1="42" x2="150" y2="240" stroke="#64748b" stroke-opacity="0.35"/>
<text x="150.0" y="258.0" fill="#94a3b8" font-size="11.5" text-anchor="middle">0</text>
<line x1="295.0" y1="42" x2="295.0" y2="240" stroke="#64748b" stroke-opacity="0.35"/>
<text x="295.0" y="258.0" fill="#94a3b8" font-size="11.5" text-anchor="middle">0.5</text>
<line x1="440" y1="42" x2="440" y2="240" stroke="#64748b" stroke-opacity="1" stroke-dasharray="4 3"/>
<text x="440.0" y="258.0" fill="#94a3b8" font-size="11.5" text-anchor="middle">1</text>
<line x1="585.0" y1="42" x2="585.0" y2="240" stroke="#64748b" stroke-opacity="0.35"/>
<text x="585.0" y="258.0" fill="#94a3b8" font-size="11.5" text-anchor="middle">1.5</text>
<text x="138.0" y="64.0" fill="#f8fafc" font-size="12.5" text-anchor="end" font-weight="600">Opus 5</text>
<line x1="501.1" y1="60" x2="485.8" y2="60" stroke="#64748b" stroke-width="2"/><circle cx="501.1" cy="60" r="5.5" fill="#2dd4bf"/><circle cx="485.8" cy="60" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="92.0" fill="#94a3b8" font-size="12.5" text-anchor="end">Qwen3.8</text>
<line x1="417.1" y1="88" x2="516.3" y2="88" stroke="#64748b" stroke-width="2"/><circle cx="417.1" cy="88" r="5.5" fill="#2dd4bf"/><circle cx="516.3" cy="88" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="120.0" fill="#94a3b8" font-size="12.5" text-anchor="end">Gemini 4 Argon</text>
<line x1="485.8" y1="116" x2="348.4" y2="116" stroke="#64748b" stroke-width="2"/><circle cx="485.8" cy="116" r="5.5" fill="#2dd4bf"/><circle cx="348.4" cy="116" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="148.0" fill="#94a3b8" font-size="12.5" text-anchor="end">GLM 5.3</text>
<line x1="340.8" y1="144" x2="470.5" y2="144" stroke="#64748b" stroke-width="2"/><circle cx="340.8" cy="144" r="5.5" fill="#2dd4bf"/><circle cx="470.5" cy="144" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="176.0" fill="#94a3b8" font-size="12.5" text-anchor="end">DeepSeek V4 Pro</text>
<line x1="356.1" y1="172" x2="440.0" y2="172" stroke="#64748b" stroke-width="2"/><circle cx="356.1" cy="172" r="5.5" fill="#2dd4bf"/><circle cx="440.0" cy="172" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="204.0" fill="#94a3b8" font-size="12.5" text-anchor="end">Kimi K3.1 Pro</text>
<line x1="417.1" y1="200" x2="333.2" y2="200" stroke="#64748b" stroke-width="2"/><circle cx="417.1" cy="200" r="5.5" fill="#2dd4bf"/><circle cx="333.2" cy="200" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="232.0" fill="#94a3b8" font-size="12.5" text-anchor="end">Fable 5</text>
<line x1="325.5" y1="228" x2="363.7" y2="228" stroke="#64748b" stroke-width="2"/><circle cx="325.5" cy="228" r="5.5" fill="#2dd4bf"/><circle cx="363.7" cy="228" r="5.5" fill="#f59e0b"/>
</svg>
<figcaption>Mean new problems (things broken, or added without being asked) over my nineteen tasks. Only Opus 5 is above one for both families of judges; the rest depend on who judges, or stay below.</figcaption>
</figure>

Opus 5 is the only one of the seven above one new problem per task under both families of judges. It also wrote the longest changes: a median diff of 757 lines, against 298 for Fable 5. That fits Cognition's largest drop, the 22.1% in overreach complaints. It is a hint, not a confirmation: nineteen tasks, one session each, an earlier Opus than theirs, and the stricter OpenAI judge does not clearly separate Opus from Fable.

The other half did not show up. Seven of my requests were phrased as questions when I wanted the change made, and in 40 of 49 sessions the model answered and stopped until I told it to go ahead. Nearly all of them did it, so there it told me about how I ask, not about which model I had. And a session with a single scripted "go ahead" has nobody in it to get frustrated. My measure counted corrections to the result. It could not count the interruptions along the way.

## How far I trust these numbers

**They are the right kind of measurement, published without the parts I would need to check it.** All the changes are relative and come without a baseline: 22.1% fewer complaints means one thing if half of the sessions had one, and another if two in a hundred did. There are no session counts and no intervals. Assignment was random at first, and then Neon's share was increased as confidence grew; the post doesn't say how the analysis handles that, and if the weeks are pooled, anything else that changed in those weeks gets mixed in. The judge isn't named. The sessions are non-enterprise ones, inside Devin's harness.

The replays are clean, but they were chosen after noticing the pattern. They illustrate the difference; they don't tell me how often it happens. And Cognition sells a product that routes work between models, so "different models suit different roles" is also its commercial argument.

None of that makes me doubt the direction, which matches what many people describe. It does stop me from quoting 22.1% as a property of Opus.

## Some of it is not the model

**Rewording a tool description removed the most striking difference.** After the merge episode, Cognition reworded Devin's merge tool to say explicitly that an approval, or a general request to land a change, is not permission to merge. With that text, both models asked first.

I find this the most useful detail in the post. Neon guessed the rule and Opus needed it written, and guessing well is worth something, because nobody writes down every rule. But the rule could be written, and then the choice of model stopped mattering for that case. Before I change models over behaviour like this, I would rather check whether I ever said where the limit was.

Nor is there one best style. The same tendency that makes Opus overreach has a side I want: it ran local tests 28% more often than Neon, and in one replay it ran the repository's pre-commit hooks in 12 of 12 runs, against 3 for Neon. Cognition also gives it the edge on frontend work. On a repository I'm going to maintain for years, a colleague who checks what nobody asked them to check may be exactly the one I want, as long as they don't merge.

## What I would count

**If two models tie on the benchmark, the tie-breaker is in the sessions you already have.** I would look for four things in them:

- **Overreach**: it did something I hadn't agreed to.
- **Needless stops**: it asked about something harmless that it could have settled.
- **Repetition**: I had to give the same instruction twice.
- **Status checks**: I had to ask how it was going.

The first two are a pair, and only make sense together. An agent that asks about everything never overreaches, and one that never asks never stops needlessly. What I want is the one that can tell the two situations apart.

I ended part two saying that no benchmark could tell me which model I want next to me on a Tuesday afternoon with three things on fire. I still think no exam will. But this suggests that the feeling behind that choice can be counted, if you count it where it happens.

---

*The Devin figures are Cognition's, taken from Lucas Kim's post of 17 December 2026; I have not been able to verify them independently. The figures from my own tasks come from the [public results of part three](https://github.com/JaviMaligno/benchmaxing-probes/tree/main/realtasks), which used Opus 5 and Gemini 4 Argon, not the Opus 5.5 and Gemini 4 Neon that Cognition compared.*
