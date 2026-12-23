---
title: "AI Is Also Rechecking the Mathematics We Took for Settled"
description: "AI doesn't only do more mathematics by solving open problems. It also redoes, verifies and refutes results we considered established. I tried it on my own PhD paper: 98 corrections, a sign that turns an identity into 2 = 0, and theorems that hold once it is fixed."
pubDate: 2027-01-14
tags: ["AI", "Mathematics", "Lean", "Research", "Verification"]
lang: en
translationKey: ai-rechecks-settled-mathematics
heroImage: "/blog/ai-rechecks-settled-mathematics.png"
repoUrl: "https://github.com/JaviMaligno/derived-deligne-lean"
linkedinLinks:
  - label: "The corrected paper (arXiv)"
    url: "https://arxiv.org/abs/2307.11414"
  - label: "When AI chooses the questions"
    url: "https://www.javieraguilar.ai/en/blog/when-ai-chooses-the-questions/"
linkedinSummary: |
  A paper can go through years of review and still have an error nobody looked for, because looking wasn't worth anyone's afternoon.

  We talk a lot about AI solving open problems. It is also doing something quieter: going back over mathematics we considered settled, line by line.

  I tried it on my own PhD paper. My supervisor and I had reviewed it many times, and so had external reviewers. The audit ended in 98 corrections. Most are typos, but 19 touch a definition or a statement, and one sign made an identity read 2 = 0.

  The theorems hold once the signs are fixed. But no reviewer had told us, and I understand why: checking signs is tedious, and you assume the authors did it. For a machine, tedious is not a reason to skip it.

  What it hasn't done is ask anything new. Solving an open problem starts from a question someone left. Auditing starts from a result someone left. Both work on what was already there.

  If you have work that everyone assumes is right because someone must have checked it, that is a good place to point an AI. Ask it for a counterexample, not for an opinion.
---

A few weeks ago I read [a post about a preprint that had been rewritten line by line in Lean 4](https://lnkd.in/p/eni3h4JS), the language in which a program checks every step of a proof. The translation exposed two errors. One was a minimum that everybody assumed existed.

I have written a lot here about AI solving open problems: [Navier–Stokes](/en/blog/navier-stokes-blows-up/), [the exponential time hypothesis](/en/blog/exponential-time-hypothesis-falls/), [the Riemann hypothesis](/en/blog/riemann-hypothesis-proof/). That post was about something else. **AI is also redoing, verifying and sometimes refuting mathematics we considered established.** In December, Google DeepMind published [Formal Papers](https://github.com/google-deepmind/formal-papers), a collection of thousands of existing papers translated into Lean by AI.

I wanted an example I could judge from the inside, so I used the one I know best: [the paper that came out of my PhD](https://arxiv.org/abs/2307.11414), written with my supervisor, Constanze Roitzheim.

<style>
.arm-fig{background:#1a1a24;border:1px solid rgba(255,255,255,0.1);border-radius:1rem;padding:1.25rem 1.25rem .5rem;margin:2rem 0}
.arm-fig svg{display:block;width:100%;height:auto;font-family:'Inter',-apple-system,system-ui,sans-serif}
.arm-fig figcaption{color:#94a3b8;font-size:.85rem;margin:.9rem .25rem;text-align:center;line-height:1.55}
</style>

## A paper that had already been reviewed

**This was not an unread draft.** I reviewed it many times, my supervisor did too, and it then went through several external reviews. Nobody reported the errors I am about to describe.

The paper studies algebraic structures in which the usual laws, such as associativity, hold only up to a correction, and the correction has its own correction, and so on. Those corrections come with signs. Swapping two objects can cost a minus sign, and in a long formula each term carries an exponent that adds up all the swaps. A good part of the work is keeping that account straight.

I gave the source to GPT-6.3 Astra, running in Codex, and asked it to act as a referee: go statement by statement, and don't call anything an error without a counterexample. It took about 20 minutes and marked 48 places as errors. Three reviewers, run with Claude, then split those 48 and redid each one: 17 were real errors, 30 were typos and one was a matter of convention.

## Two equals zero

**The most serious error was in a definition we had introduced ourselves**, that of a *J-algebra*. It contains a relation with a long sign, and the printed sign is wrong.

The smallest case that shows it needs only the multiplication of the integers. Take the product $x\cdot y$ and insert "do nothing" into one of its inputs. There are two places to insert it, so you get the product twice. The relation computes the same thing in two pieces, one per input, and each piece gives the product once: $2 = 1 + 1$. With the sign we printed, the two pieces have opposite signs, and the relation says $2 = 1 - 1$.

<figure class="arm-fig">
<svg viewBox="0 0 600 236" role="img" aria-label="The same relation with two signs. With the corrected sign, two insertions equal one plus one, so two equals two. With the printed sign, the second term is subtracted, and the relation claims that two equals zero.">
  <text x="150" y="26" text-anchor="middle" font-size="13" fill="#5eead4" font-weight="700">Corrected sign</text>
  <text x="450" y="26" text-anchor="middle" font-size="13" fill="#fbbf24" font-weight="700">Sign as printed</text>
  <line x1="300" y1="14" x2="300" y2="222" stroke="rgba(255,255,255,0.1)"/>
  <g font-size="11.5" fill="#94a3b8" text-anchor="middle">
    <text x="62" y="58">both inputs</text><text x="158" y="58">input 1</text><text x="244" y="58">input 2</text>
    <text x="362" y="58">both inputs</text><text x="458" y="58">input 1</text><text x="544" y="58">input 2</text>
  </g>
  <g fill="#0f1117" stroke="#2dd4bf" stroke-width="1.5">
    <rect x="26" y="70" width="72" height="62" rx="8"/><rect x="126" y="70" width="64" height="62" rx="8"/><rect x="212" y="70" width="64" height="62" rx="8"/>
  </g>
  <g fill="#0f1117" stroke="#f59e0b" stroke-width="1.5">
    <rect x="326" y="70" width="72" height="62" rx="8"/><rect x="426" y="70" width="64" height="62" rx="8"/><rect x="512" y="70" width="64" height="62" rx="8"/>
  </g>
  <g font-size="27" fill="#f8fafc" font-weight="700" text-anchor="middle">
    <text x="62" y="111">2</text><text x="158" y="111">1</text><text x="244" y="111">1</text>
    <text x="362" y="111">2</text><text x="458" y="111">1</text><text x="544" y="111">1</text>
  </g>
  <g font-size="21" text-anchor="middle" font-weight="700">
    <text x="112" y="108" fill="#94a3b8">=</text><text x="201" y="108" fill="#5eead4">+</text>
    <text x="412" y="108" fill="#94a3b8">=</text><text x="501" y="108" fill="#fbbf24">−</text>
  </g>
  <text x="150" y="186" text-anchor="middle" font-size="24" font-weight="700" fill="#5eead4">2 = 2</text>
  <text x="450" y="186" text-anchor="middle" font-size="24" font-weight="700" fill="#fbbf24">2 = 0</text>
</svg>
<figcaption>One sign decides whether the relation is true. The smallest case that detects it only uses the product of the integers.</figcaption>
</figure>

The origin is almost disappointing. In my thesis, one expression appears in several sums of the same formula. In one of them I wrote only its first half. The paper inherited it.

**The structure exists; the formula we gave for it was wrong.** Once the sign is corrected, the results that depended on it hold. But anyone who had used the printed definition to calculate would have got nonsense.

## Why nobody saw it

I don't think the reviewers did a bad job. **Checking signs costs a lot and seems to contribute little**, so almost nobody does it, and it is assumed that the authors did. I would probably have assumed the same about someone else's paper.

There is also a question of taste. In a private conversation, one of the leading people in the field dismissed the idea of sitting down to work out the signs: what mattered to him was the conceptual part. I think the conceptual part is arguably the more important one, and I have no problem with that preference. But without the signs you don't have the final truth, and the final truth can break the concept.

It happens at the top too. In October, OpenAI published 719 manuscripts written by an internal model, and [the next day it withdrew three of them over a sign error](/en/blog/when-ai-chooses-the-questions/).

An AI doesn't mind the tedium. That changes which checks are worth doing, and it is the part of this story that travels beyond my paper.

## From an opinion to a proof

**A model saying "this is wrong" is a lead. A counterexample or a proof is evidence.** So the second step was to formalize the paper in Lean, corrections included.

The general theory it needs wasn't in Mathlib, the standard Lean library. We started from [lean-operads](https://github.com/landonfox00/lean-operads), an open library, and built the rest. Claude wrote the Lean and Astra audited it batch by batch, comparing what had been proved with what the paper says. I set the scope and settled what the corrected statements should say. Ten days later there were some 141,000 lines, and [the complete project](https://github.com/JaviMaligno/derived-deligne-lean) compiles from scratch without gaps or added axioms.

The list of corrections grew along the way, from those first 48 marks to 98 corrections:

<figure class="arm-fig">
<svg viewBox="0 0 600 236" role="img" aria-label="The 98 corrections by severity: 40 typos, 21 conventions to clarify, 19 that affect a definition or statement, 13 local sign or index errors, and 5 inherited from cited papers.">
  <g font-size="12.5" fill="#e2e8f0" text-anchor="end">
    <text x="236" y="38">Typo</text><text x="236" y="80">Convention to clarify</text><text x="236" y="122">Affects a definition or statement</text><text x="236" y="164">Local sign or index error</text><text x="236" y="206">Inherited from a cited paper</text>
  </g>
  <g fill="#475569">
    <rect x="250" y="22" width="300" height="24" rx="3"/><rect x="250" y="64" width="157.5" height="24" rx="3"/><rect x="250" y="190" width="37.5" height="24" rx="3"/>
  </g>
  <rect x="250" y="106" width="142.5" height="24" rx="3" fill="#f59e0b"/>
  <rect x="250" y="148" width="97.5" height="24" rx="3" fill="#2dd4bf"/>
  <g font-size="13" font-weight="700" fill="#f8fafc">
    <text x="558" y="39">40</text><text x="415" y="81">21</text><text x="400" y="123">19</text><text x="355" y="165">13</text><text x="295" y="207">5</text>
  </g>
</svg>
<figcaption>The 98 corrections by severity. Most don't change the mathematics; 19 touch something the paper defines or states.</figcaption>
</figure>

Two things surprised me. **A single pass is not an audit**: many of the corrections only appeared when each statement had to be written precisely enough for a machine to accept it. And **correcting can also improve**: the proof of one corollary had a gap, and closing it led to a direct argument that doesn't need one of the hypotheses we had asked for. The corrected version proves more than the original.

## What this doesn't guarantee

**Lean checks that a proof proves its statement. It doesn't check that the statement is the one in the paper.** I covered that gap when I wrote about [the Riemann hypothesis proof nobody has read](/en/blog/riemann-hypothesis-proof/), and here it is the same. The comparison was done by another model, from another company, which reduces the risk without removing it.

Nor is all of it in Lean: 46 of the 98 corrections are machine-checked, and the rest were derived on paper, some with a part in Lean.

And scale calls for caution. The authors of Formal Papers [say they expect mistakes in their formalizations](https://github.com/google-deepmind/formal-papers#formalization-accuracy-expect-mistakes), and that the notes about problems should not be read as claims of errors in the papers. That seems right to me. When a machine says a paper is wrong, the first suspect is still the translation. In my case I could tell the difference because I had written the paper.

## Still on what was already there

A few months ago I asked [what happens if AI also learns to choose the questions](/en/blog/when-ai-chooses-the-questions/). This experience gives me a partial answer.

<figure class="arm-fig">
<svg viewBox="0 0 600 226" role="img" aria-label="AI solving goes from an existing question to an answer. AI auditing goes from an existing result to a verified, corrected or refuted result. Both start from something people left. A third row, which would lead to a new question, is dashed and marked not yet.">
  <defs><marker id="arm-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker></defs>
  <text x="110" y="22" text-anchor="middle" font-size="11.5" fill="#94a3b8">what was already there</text>
  <text x="484" y="22" text-anchor="middle" font-size="11.5" fill="#94a3b8">what AI adds</text>
  <g fill="#0f1117" stroke="#2dd4bf" stroke-width="1.5">
    <rect x="20" y="36" width="180" height="44" rx="8"/><rect x="20" y="98" width="180" height="44" rx="8"/>
    <rect x="384" y="36" width="200" height="44" rx="8"/><rect x="384" y="98" width="200" height="44" rx="8"/>
  </g>
  <rect x="384" y="160" width="200" height="44" rx="8" fill="none" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="5 5"/>
  <g font-size="13" fill="#f8fafc" text-anchor="middle">
    <text x="110" y="63">an open question</text><text x="110" y="125">an accepted result</text>
    <text x="484" y="63">an answer</text><text x="484" y="125">verified, fixed or refuted</text>
  </g>
  <text x="484" y="187" text-anchor="middle" font-size="13" fill="#fbbf24">a new question: not yet</text>
  <g stroke="#64748b" stroke-width="2" marker-end="url(#arm-a)"><path d="M204,58 H378"/><path d="M204,120 H378"/></g>
  <g font-size="12" fill="#5eead4" text-anchor="middle"><text x="291" y="50">solve</text><text x="291" y="112">audit</text></g>
</svg>
<figcaption>Solving starts from a question someone left; auditing, from a result someone left. Neither has led us to new questions yet.</figcaption>
</figure>

**Solving and auditing look like opposite activities, but both work on what has already been done**, whether that is a question or a result. The closest thing to an exception in my paper was that corollary. The model that found the gap also pointed out that the argument could do without the hypothesis, and it was right. I decided it was worth pursuing. It is a real improvement, and still an improvement on a statement we had already written: nobody came out of this with a new problem to work on.

I don't take that as a permanent limit. It is what I have seen so far.

In the meantime, there is an enormous amount of mathematics that we consider settled because someone must have checked it. Now it can be checked. If you have a paper of your own, I recommend starting there: you are the person best placed to know whether the machine is right, and it is better to find the error yourself.

---

*The corrected version is on [arXiv](https://arxiv.org/abs/2307.11414). The [Lean repository](https://github.com/JaviMaligno/derived-deligne-lean) includes the formalization and the full list of corrections.*
