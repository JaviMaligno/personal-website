---
title: "Why Prompt Caching Only Keeps the Beginning"
description: "Every LLM API caches only an identical prefix, which looks arbitrary. It isn't. I reused cached passages out of position on an open model: fixing the position is free and changes nothing, what costs accuracy is what each cached token had already read, and how much depends on the task."
pubDate: 2026-12-29
tags: ["AI", "LLM", "Prompt Caching", "Inference", "Research"]
lang: en
translationKey: why-only-the-prefix-is-cached
heroImage: "/blog/why-only-the-prefix-is-cached.png"
repoUrl: https://github.com/JaviMaligno/kv-cache-beyond-prefix
linkedinImage: /blog/why-only-the-prefix-is-cached-fig-5.png
linkedinLinks:
  - label: "Where I measured the 41 % and the 5.2x"
    url: https://www.javieraguilar.ai/en/blog/when-the-fact-stops-being-true
linkedinSummary: |
  Prompt caching only discounts the part of your prompt that is identical from the very first token. Change one character near the top and everything after it is billed again. It looks arbitrary. It isn't.

  What the cache stores isn't your text, it's the notes the model took while reading it. Two things go into those notes. One is each token's position, and that can be corrected exactly: it's a rotation. The other is what the token had already read before it, and that can't: a passage cached on its own never read what now sits in front of it.

  I measured how much that costs on an open 3B model. On questions that combine several passages, pasting separately cached passages lost between a quarter and two fifths of the score, and fixing their position recovered nothing. On few-shot prompts it lost most of it: with 32 examples, accuracy went from 0.86 to 0.24.

  So the prefix rule isn't a limitation providers forgot to remove. It's the only reuse that gives you exactly the same output. Reuse beyond it exists, in research and in open-source serving, but it trades accuracy for speed, by an amount that depends on the task.

  If you call models through an API, the practical rule doesn't change: what never changes goes first; timestamps, IDs and the question go last.
---

<style>
.pfx-fig { margin: 2rem 0; }
.pfx-fig svg { width: 100%; height: auto; background: #1a1a24; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; }
.pfx-fig figcaption { margin-top: 0.6rem; font-size: 0.9rem; color: #94a3b8; line-height: 1.5; }
.pfx-short { margin: 1.5rem 0 2rem; padding: 1rem 1.25rem; border: 1px solid rgba(45,212,191,0.35); border-radius: 8px; background: rgba(45,212,191,0.06); }
.pfx-short p { margin: 0 0 0.5rem; }
.pfx-short ul { margin: 0; }
.pfx-rot-slow { transform-box: view-box; transform-origin: 120px 140px; animation: pfx-turn 6s ease-in-out infinite; }
.pfx-rot-fast { transform-box: view-box; transform-origin: 240px 110px; animation: pfx-turn-fast 6s ease-in-out infinite; }
.pfx-pos-a { animation: pfx-fade-out 6s ease-in-out infinite; }
.pfx-pos-b { opacity: 0; animation: pfx-fade-in 6s ease-in-out infinite; }
.pfx-attn path { stroke-dasharray: 260; stroke-dashoffset: 260; animation: pfx-draw 6s ease-in-out infinite; }
@keyframes pfx-turn { 0%, 15% { transform: rotate(0deg); } 55%, 85% { transform: rotate(-140deg); } 100% { transform: rotate(0deg); } }
@keyframes pfx-turn-fast { 0%, 15% { transform: rotate(0deg); } 55%, 85% { transform: rotate(-420deg); } 100% { transform: rotate(0deg); } }
@keyframes pfx-fade-out { 0%, 30% { opacity: 1; } 45%, 88% { opacity: 0; } 100% { opacity: 1; } }
@keyframes pfx-fade-in { 0%, 30% { opacity: 0; } 45%, 88% { opacity: 1; } 100% { opacity: 0; } }
@keyframes pfx-draw { 0%, 10% { stroke-dashoffset: 260; } 50%, 90% { stroke-dashoffset: 0; } 100% { stroke-dashoffset: 260; } }
@media (prefers-reduced-motion: reduce) {
  .pfx-rot-slow, .pfx-rot-fast, .pfx-pos-a, .pfx-pos-b { animation: none; }
  .pfx-attn path { animation: none; stroke-dashoffset: 0; }
}
</style>

If you call language models through an API, prompt caching is the biggest discount on your bill. Send the same long system prompt again within a few minutes and the provider charges a fraction of the price for it: a tenth on most Claude and OpenAI models. In [When the Fact Stops Being True](/en/blog/when-the-fact-stops-being-true) I made an agent's instructions three and a half times longer and its bill went down 41 %, because the longer instructions crossed the minimum size for caching. The same content with a block that changed every step moved to the front cost 5.2 times more.

That second number is the rule everybody runs into: **only an identical beginning is reused**. Change one token near the top and everything after it is read and billed again, even if it is the same text you sent a minute ago. It looks arbitrary. A retrieved document is the same document whether it comes first or fifth, so why can't its cached copy be reused wherever it lands? I read what the research says and then measured it on an open model.

<div class="pfx-short">
<p><strong>The short version</strong></p>
<ul>
<li><strong>Every API caches only an identical prefix</strong>, and changing one token invalidates everything after it.</li>
<li><strong>It isn't arbitrary.</strong> Moving a cached passage to another position can be corrected exactly. What can't be corrected is that every cached token already summarises the text it read before it, and a passage cached on its own never read what now sits in front of it.</li>
<li><strong>That costs accuracy, by an amount that depends on the task.</strong> In my tests: nothing measurable when the passage doesn't need what comes before it, a quarter to two fifths of the score on questions that combine passages, and most of it on few-shot prompts.</li>
<li><strong>For API users the rule stays:</strong> what never changes goes first; timestamps, IDs and the question go last.</li>
</ul>
</div>

## Every API caches the prefix, and only the prefix

**I checked the current documentation of seven providers: all of them reuse only an identical prefix.** Anthropic, OpenAI, Google Gemini, AWS Bedrock, DeepSeek, Mistral and xAI differ in the details (the minimum size, how long an entry lives, whether writing to the cache costs extra), but none of them reuses anything that is not at the start.

The way they do it explains my 5.2x. The prompt is cut into blocks, and each block is stored under a hash of its own content *plus the hash of the block before it*. [vLLM](https://docs.vllm.ai/en/latest/design/prefix_caching.html), the open-source serving engine, documents exactly this, and [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) describes its hash as cumulative. Change one token in block 2 and block 2 gets a new hash; block 3 includes that hash, so it misses too, and so does everything after it.

<figure class="pfx-fig">
<svg viewBox="0 0 600 220" role="img" aria-label="A prompt cut into five blocks, each hashed together with the hash of the block before it: changing one token in block 2 changes the hash of block 2 and of every block after it, so only block 1 is read from the cache." xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,system-ui,sans-serif">
  <text x="20" y="30" fill="#e2e8f0" font-size="13" font-weight="600">Request 1</text>
  <g font-size="12" text-anchor="middle">
    <rect x="20" y="42" width="100" height="40" rx="5" fill="#0f2a2a" stroke="#2dd4bf"/><text x="70" y="60" fill="#e2e8f0">instructions</text><text x="70" y="75" fill="#5eead4" font-family="ui-monospace,monospace" font-size="10">h1</text>
    <rect x="135" y="42" width="100" height="40" rx="5" fill="#0f2a2a" stroke="#2dd4bf"/><text x="185" y="60" fill="#e2e8f0">tools</text><text x="185" y="75" fill="#5eead4" font-family="ui-monospace,monospace" font-size="10">h2 = H(h1, …)</text>
    <rect x="250" y="42" width="100" height="40" rx="5" fill="#0f2a2a" stroke="#2dd4bf"/><text x="300" y="60" fill="#e2e8f0">document</text><text x="300" y="75" fill="#5eead4" font-family="ui-monospace,monospace" font-size="10">h3 = H(h2, …)</text>
    <rect x="365" y="42" width="100" height="40" rx="5" fill="#0f2a2a" stroke="#2dd4bf"/><text x="415" y="60" fill="#e2e8f0">chat so far</text><text x="415" y="75" fill="#5eead4" font-family="ui-monospace,monospace" font-size="10">h4 = H(h3, …)</text>
    <rect x="480" y="42" width="100" height="40" rx="5" fill="#1f2937" stroke="#64748b"/><text x="530" y="66" fill="#94a3b8">question</text>
  </g>
  <text x="20" y="124" fill="#e2e8f0" font-size="13" font-weight="600">Request 2: one date changed in the tools block</text>
  <g font-size="12" text-anchor="middle">
    <rect x="20" y="136" width="100" height="40" rx="5" fill="#0f2a2a" stroke="#2dd4bf"/><text x="70" y="154" fill="#e2e8f0">instructions</text><text x="70" y="169" fill="#5eead4" font-family="ui-monospace,monospace" font-size="10">h1 ✓ hit</text>
    <rect x="135" y="136" width="100" height="40" rx="5" fill="#2a1f0a" stroke="#f59e0b"/><text x="185" y="154" fill="#e2e8f0">tools*</text><text x="185" y="169" fill="#fbbf24" font-family="ui-monospace,monospace" font-size="10">h2' ✗</text>
    <rect x="250" y="136" width="100" height="40" rx="5" fill="#2a1f0a" stroke="#f59e0b" stroke-dasharray="4 3"/><text x="300" y="154" fill="#e2e8f0">document</text><text x="300" y="169" fill="#fbbf24" font-family="ui-monospace,monospace" font-size="10">h3' ✗</text>
    <rect x="365" y="136" width="100" height="40" rx="5" fill="#2a1f0a" stroke="#f59e0b" stroke-dasharray="4 3"/><text x="415" y="154" fill="#e2e8f0">chat so far</text><text x="415" y="169" fill="#fbbf24" font-family="ui-monospace,monospace" font-size="10">h4' ✗</text>
    <rect x="480" y="136" width="100" height="40" rx="5" fill="#1f2937" stroke="#64748b"/><text x="530" y="160" fill="#94a3b8">question</text>
  </g>
  <text x="300" y="205" fill="#94a3b8" font-size="11.5" text-anchor="middle">same text, new hash: everything after the first change is read and billed again</text>
</svg>
<figcaption>Each block's key includes the key of the block before it, so one changed token invalidates every block after it, however identical their text.</figcaption>
</figure>

**Conclusion of this part: the chain of hashes is why order matters.** But the chain is an engineering choice, and engineering choices can be changed. The real question is whether a cached block that now sits after *different* text would still be correct, and for that we have to look at what is actually cached.

## What is cached, and the two things that break when you move it

**What is cached is not your text, but the notes the model took while reading it.** As a model reads a prompt, it computes for every token, at every layer, two vectors: a *key*, which later tokens use to decide whether this token is relevant to them, and a *value*, the information they take from it if it is. Together they are the [KV cache](https://huggingface.co/docs/transformers/en/kv_cache), and reusing them is what prompt caching saves. Two things go into those notes besides the token itself.

**The first is the token's position, and it can be corrected exactly.** Most open models mark position with [RoPE](https://arxiv.org/abs/2104.09864): each key is split into pairs of numbers, and each pair is turned like a clock hand by an angle that grows with the token's position, some pairs fast, some slow. To move a cached key from position 0 to position 1,000 you just turn every pair further, by the angle 1,000 positions would have added. On the model I used, encoding a passage directly at position 4,000 and encoding it at 0 and turning it gives the same keys, down to floating-point noise.

**The second is what the token read, and that cannot.** A token's notes are computed by [attending](https://jalammar.github.io/illustrated-transformer/) to every token before it: "Paris" after "The capital of France is" carries something of that sentence. A passage cached on its own never read the text that now sits in front of it, so its notes describe a reading that never happened in this prompt. No turning adds that; the only exact fix is to recompute the notes, which is the work caching was meant to save.

<figure class="pfx-fig">
<svg viewBox="0 0 600 300" role="img" aria-label="Animation. Left: a key drawn as an arrow on a dial turns as the token moves from position 0 to position 1,000, and a second, faster dial turns too; moving a cached key to a new position is just turning it further, which is exact. Right: the word Paris read after 'The capital of France is' has attention lines to the earlier words, while the same word cached on its own has none; no turning adds what it never read." xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,system-ui,sans-serif">
  <text x="150" y="26" fill="#e2e8f0" font-size="14" font-weight="600" text-anchor="middle">Position: a rotation</text>
  <text x="150" y="44" fill="#94a3b8" font-size="11.5" text-anchor="middle">each key is turned by an angle set by its position</text>
  <circle cx="120" cy="140" r="70" fill="none" stroke="#64748b" stroke-dasharray="3 4"/>
  <circle cx="120" cy="140" r="3" fill="#e2e8f0"/>
  <g class="pfx-rot-slow"><line x1="120" y1="140" x2="190" y2="140" stroke="#2dd4bf" stroke-width="4" stroke-linecap="round"/><polygon points="190,133 204,140 190,147" fill="#2dd4bf"/></g>
  <circle cx="240" cy="110" r="28" fill="none" stroke="#64748b" stroke-dasharray="3 4"/>
  <circle cx="240" cy="110" r="2" fill="#e2e8f0"/>
  <g class="pfx-rot-fast"><line x1="240" y1="110" x2="266" y2="110" stroke="#5eead4" stroke-width="3" stroke-linecap="round"/></g>
  <text x="240" y="156" fill="#94a3b8" font-size="10.5" text-anchor="middle">another pair of</text>
  <text x="240" y="169" fill="#94a3b8" font-size="10.5" text-anchor="middle">numbers, faster</text>
  <text class="pfx-pos-a" x="120" y="236" fill="#e2e8f0" font-size="13" text-anchor="middle" font-family="ui-monospace,monospace">position 0</text>
  <text class="pfx-pos-b" x="120" y="236" fill="#fbbf24" font-size="13" text-anchor="middle" font-family="ui-monospace,monospace">position 1,000</text>
  <text x="150" y="268" fill="#5eead4" font-size="12" text-anchor="middle">moving a cached key = turning it further</text>
  <text x="150" y="285" fill="#5eead4" font-size="12" text-anchor="middle" font-weight="600">exact, and nearly free</text>
  <line x1="300" y1="20" x2="300" y2="285" stroke="rgba(255,255,255,0.08)"/>
  <text x="450" y="26" fill="#e2e8f0" font-size="14" font-weight="600" text-anchor="middle">What it read: not a rotation</text>
  <text x="450" y="44" fill="#94a3b8" font-size="11.5" text-anchor="middle">each token's notes summarise the words before it</text>
  <g font-size="11.5" text-anchor="middle" fill="#e2e8f0">
    <rect x="318" y="92" width="40" height="24" rx="4" fill="#1f2937" stroke="#64748b"/><text x="338" y="108">The</text>
    <rect x="363" y="92" width="52" height="24" rx="4" fill="#1f2937" stroke="#64748b"/><text x="389" y="108">capital</text>
    <rect x="420" y="92" width="26" height="24" rx="4" fill="#1f2937" stroke="#64748b"/><text x="433" y="108">of</text>
    <rect x="451" y="92" width="52" height="24" rx="4" fill="#1f2937" stroke="#64748b"/><text x="477" y="108">France</text>
    <rect x="508" y="92" width="24" height="24" rx="4" fill="#1f2937" stroke="#64748b"/><text x="520" y="108">is</text>
    <rect x="537" y="92" width="48" height="24" rx="4" fill="#0f2a2a" stroke="#2dd4bf"/><text x="561" y="108">Paris</text>
  </g>
  <g class="pfx-attn" fill="none" stroke="#2dd4bf" stroke-width="1.6">
    <path d="M561 92 C 520 58, 380 58, 338 92"/><path d="M561 92 C 530 66, 420 66, 389 92"/><path d="M561 92 C 535 72, 500 72, 477 92"/><path d="M561 92 C 550 80, 530 80, 520 92"/>
  </g>
  <text x="451" y="136" fill="#94a3b8" font-size="10.5" text-anchor="middle">in context: "Paris" looked back at the words before it</text>
  <rect x="425" y="166" width="52" height="26" rx="4" fill="#2a1f0a" stroke="#f59e0b"/><text x="451" y="183" fill="#e2e8f0" font-size="11.5" text-anchor="middle">Paris</text>
  <text x="451" y="210" fill="#94a3b8" font-size="10.5" text-anchor="middle">cached on its own: nothing before it to look at</text>
  <text x="450" y="268" fill="#fbbf24" font-size="12" text-anchor="middle">no turning adds what was never read</text>
  <text x="450" y="285" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="600">only recomputing fixes it</text>
</svg>
<figcaption>Position is a rotation, so a cached key can be moved anywhere exactly. What a token read before it is baked into its notes, and no rotation puts it there.</figcaption>
</figure>

Both effects are visible inside the model. The next figure compares, layer by layer, the notes of passages cached separately with the ones a full computation of the same prompt produces. At the first layer nothing has been read yet, so once the position is fixed the cached notes are exact. From the second layer on, every layer has read the one below, and the cached notes drift.

<figure class="pfx-fig">
<svg viewBox="0 0 600 330" role="img" aria-label="Mean cosine distance between reused and true keys and values per layer on HotpotQA: fixing the position brings the keys to zero at layer 0, but from layer 1 on the reused keys and values drift from the true ones, and the values are identical with or without the position fix." xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,system-ui,sans-serif"><line x1="60" y1="290" x2="580" y2="290" stroke="#64748b"/><line x1="60" y1="290" x2="60" y2="95" stroke="#64748b"/><text x="52" y="294.0" fill="#94a3b8" font-size="11" text-anchor="end">0.0</text><line x1="60" y1="290.0" x2="580" y2="290.0" stroke="rgba(255,255,255,0.06)"/><text x="52" y="250.66666666666666" fill="#94a3b8" font-size="11" text-anchor="end">0.1</text><line x1="60" y1="246.66666666666666" x2="580" y2="246.66666666666666" stroke="rgba(255,255,255,0.06)"/><text x="52" y="207.33333333333331" fill="#94a3b8" font-size="11" text-anchor="end">0.2</text><line x1="60" y1="203.33333333333331" x2="580" y2="203.33333333333331" stroke="rgba(255,255,255,0.06)"/><text x="52" y="164.0" fill="#94a3b8" font-size="11" text-anchor="end">0.3</text><line x1="60" y1="160.0" x2="580" y2="160.0" stroke="rgba(255,255,255,0.06)"/><text x="52" y="120.66666666666666" fill="#94a3b8" font-size="11" text-anchor="end">0.4</text><line x1="60" y1="116.66666666666666" x2="580" y2="116.66666666666666" stroke="rgba(255,255,255,0.06)"/><text x="60.0" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">0</text><text x="134.28571428571428" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">5</text><text x="208.57142857142858" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">10</text><text x="282.8571428571429" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">15</text><text x="357.14285714285717" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">20</text><text x="431.42857142857144" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">25</text><text x="505.7142857142857" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">30</text><text x="580.0" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">35</text><text x="320.0" y="324" fill="#94a3b8" font-size="12" text-anchor="middle">layer</text><text x="16" y="192.5" fill="#94a3b8" font-size="12" text-anchor="middle" transform="rotate(-90 16 192.5)">distance to full prefill</text><polyline fill="none" stroke="#f59e0b" stroke-width="2.2" stroke-dasharray="5 4" points="60.0,286.7 74.9,218.9 89.7,169.4 104.6,119.4 119.4,95.0 134.3,169.1 149.1,96.5 164.0,142.3 178.9,114.4 193.7,95.0 208.6,139.4 223.4,128.0 238.3,146.3 253.1,112.1 268.0,113.4 282.9,110.7 297.7,125.8 312.6,155.7 327.4,203.9 342.3,162.5 357.1,216.6 372.0,172.3 386.9,160.1 401.7,134.5 416.6,105.4 431.4,135.4 446.3,128.4 461.1,266.4 476.0,125.7 490.9,180.9 505.7,126.1 520.6,146.9 535.4,162.4 550.3,174.9 565.1,137.1 580.0,183.7"/><polyline fill="none" stroke="#2dd4bf" stroke-width="2.2"  points="60.0,290.0 74.9,289.9 89.7,289.0 104.6,287.5 119.4,287.7 134.3,286.8 149.1,285.5 164.0,284.6 178.9,283.9 193.7,286.6 208.6,285.1 223.4,284.5 238.3,283.8 253.1,286.1 268.0,285.1 282.9,285.4 297.7,285.1 312.6,280.9 327.4,285.4 342.3,279.6 357.1,274.3 372.0,247.5 386.9,257.7 401.7,274.0 416.6,270.8 431.4,258.7 446.3,268.9 461.1,282.9 476.0,267.3 490.9,279.2 505.7,270.3 520.6,260.3 535.4,250.9 550.3,254.4 565.1,283.3 580.0,286.5"/><polyline fill="none" stroke="#5eead4" stroke-width="2.2" stroke-dasharray="2 3" points="60.0,290.0 74.9,288.7 89.7,286.2 104.6,285.8 119.4,285.4 134.3,275.3 149.1,280.1 164.0,275.3 178.9,283.0 193.7,281.6 208.6,280.6 223.4,277.6 238.3,280.6 253.1,281.0 268.0,280.4 282.9,278.1 297.7,277.1 312.6,267.5 327.4,268.4 342.3,261.3 357.1,244.7 372.0,253.1 386.9,257.0 401.7,253.9 416.6,262.7 431.4,269.5 446.3,251.7 461.1,261.0 476.0,266.5 490.9,267.1 505.7,275.3 520.6,269.5 535.4,281.1 550.3,279.6 565.1,269.3 580.0,274.0"/><line x1="80" y1="26" x2="108" y2="26" stroke="#f59e0b" stroke-width="2.2" stroke-dasharray="5 4"/><text x="116" y="30" fill="#e2e8f0" font-size="12">keys, position not fixed</text><line x1="80" y1="46" x2="108" y2="46" stroke="#2dd4bf" stroke-width="2.2" /><text x="116" y="50" fill="#e2e8f0" font-size="12">keys, position fixed</text><line x1="80" y1="66" x2="108" y2="66" stroke="#5eead4" stroke-width="2.2" stroke-dasharray="2 3"/><text x="116" y="70" fill="#e2e8f0" font-size="12">values (what the token read)</text></svg>
<figcaption>Fixing the position makes the first layer exact and leaves the rest drifting from what the model computes in context. The values are the same with or without the position fix, because rotation only touches keys. Without the fix the keys are far off, and yet, as the experiments below show, accuracy was the same either way.</figcaption>
</figure>

**Conclusion of this part: the prefix is the only reuse in which every cached note is exactly what the model would compute.** Everything else is an approximation, and the question becomes how much accuracy it costs.

## What research has tried

**Several methods reuse cached passages out of position and patch the damage, all of them approximately.**

- [CacheBlend](https://arxiv.org/abs/2405.16444) (EuroSys 2025) turns the keys and recomputes the ~15 % of tokens whose notes drift most; it reports the first token arriving 2.2 to 3.3 times sooner than computing everything. It is the one method available in open-source serving, through [LMCache](https://docs.lmcache.ai/).
- [EPIC](https://arxiv.org/abs/2410.15332) (ICML 2025) recomputes only the first few tokens of each passage, which hog attention when a passage is cached as if it started the prompt.
- [APE](https://arxiv.org/abs/2502.05431) (ICLR 2025) puts a shared prefix in front of every passage and rescales attention. It reports that reusing cached passages without any fix loses 49 % of the accuracy on [few-shot](https://en.wikipedia.org/wiki/Few-shot_learning) tasks, prompts that teach the task with worked examples.
- [Block-Attention](https://arxiv.org/abs/2409.15355) (ICLR 2025) and [KVLink](https://arxiv.org/abs/2502.16002) retrain the model so that passages cached separately work together. KVLink's starting point is the clearest picture of the problem: on Llama-3.1-8B, answering [Natural Questions](https://github.com/google-research-datasets/natural-questions) from ten retrieved documents, the share of correct answers drops from 71.3 % to 28.9 % when the documents are cached separately and pasted.

**Conclusion of this part: none of this is offered by an API, because the output is no longer exactly what you would get without the cache.**

## The experiment

**I wanted to see the gap on one model myself, and to separate the part position explains from the part reading explains.** I used [Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct), a small open model that runs on two of [Kaggle](https://www.kaggle.com/docs/notebooks)'s free GPUs, and wrote the reuse from scratch on [Hugging Face Transformers](https://huggingface.co/docs/transformers/index). Before any run I checked that it is exact where it should be: a cached passage reused in its original position gives exactly the same output as computing it. The code, the tests and the raw results are [on GitHub](https://github.com/JaviMaligno/kv-cache-beyond-prefix).

Three experiments, each with one question:

| | Question | Test |
|---|---|---|
| **A** | How much does pasting cached passages cost, and what recovers it? | Questions over ~10 Wikipedia passages, each cached separately |
| **B1** | Does it matter *what* a passage was moved behind? | The same passage placed first, after the passage it depends on, or after unrelated ones |
| **B2** | What about examples in a few-shot prompt? | 16 or 32 worked examples, each cached separately |

## A: fixing the position recovers nothing

**Question: when passages are cached separately and pasted, how much is lost, and which fix brings it back?** The test uses 200 questions from [HotpotQA](https://hotpotqa.github.io/) and 200 from [2WikiMultihopQA](https://github.com/Alab-NII/2wikimultihop), two benchmarks of "multi-hop" questions whose answer needs facts from two of about ten Wikipedia passages (around 5,500 tokens of context). The score is [F1](https://en.wikipedia.org/wiki/F-score), the word overlap between the model's answer and the correct one, from 0 to 1.

**Answer: pasting cost 0.20 F1 on HotpotQA (0.50 → 0.30) and 0.10 on 2WikiMultihopQA (0.39 → 0.29), and fixing the position did not change it.** The model gave the same answer as the full computation on only 36 % and 20 % of the questions.

<figure class="pfx-fig">
<svg viewBox="0 0 600 260" role="img" aria-label="F1 on multi-hop questions when the passages are cached separately and pasted together: pasting with the position fixed loses 0.20 F1 on HotpotQA and 0.10 on 2WikiMultihopQA; recomputing the 15 percent of tokens that drift most recovers about half and four fifths of that gap." xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,system-ui,sans-serif"><text x="155" y="28" fill="#e2e8f0" font-size="13" font-weight="600" text-anchor="middle">HotpotQA</text><text x="134" y="63" fill="#e2e8f0" font-size="11" text-anchor="end">pasted, position fixed</text><rect x="140" y="52" width="69.0" height="15" rx="2" fill="#f59e0b" opacity="0.9"/><text x="213.0" y="63" fill="#94a3b8" font-size="10.5">0.30 · 0 %</text><text x="134" y="93" fill="#e2e8f0" font-size="11" text-anchor="end">EPIC-lite (16)</text><rect x="140" y="82" width="78.6" height="15" rx="2" fill="#94a3b8" opacity="0.9"/><text x="222.6" y="93" fill="#94a3b8" font-size="10.5">0.35 · 2 %</text><text x="134" y="123" fill="#e2e8f0" font-size="11" text-anchor="end">shared prefix</text><rect x="140" y="112" width="76.9" height="15" rx="2" fill="#94a3b8" opacity="0.9"/><text x="220.9" y="123" fill="#94a3b8" font-size="10.5">0.34 · 0 %</text><text x="134" y="153" fill="#e2e8f0" font-size="11" text-anchor="end">CacheBlend-lite 5 %</text><rect x="140" y="142" width="84.3" height="15" rx="2" fill="#2dd4bf" opacity="0.9"/><text x="228.3" y="153" fill="#94a3b8" font-size="10.5">0.37 · 5 %</text><text x="134" y="183" fill="#e2e8f0" font-size="11" text-anchor="end">CacheBlend-lite 15 %</text><rect x="140" y="172" width="92.5" height="15" rx="2" fill="#2dd4bf" opacity="0.9"/><text x="236.5" y="183" fill="#94a3b8" font-size="10.5">0.41 · 15 %</text><text x="134" y="213" fill="#e2e8f0" font-size="11" text-anchor="end">full prefill</text><rect x="140" y="202" width="114.7" height="15" rx="2" fill="#64748b" opacity="0.9"/><text x="258.7" y="213" fill="#94a3b8" font-size="10.5">0.50</text><text x="445" y="28" fill="#e2e8f0" font-size="13" font-weight="600" text-anchor="middle">2WikiMultihopQA</text><text x="424" y="63" fill="#e2e8f0" font-size="11" text-anchor="end">pasted, position fixed</text><rect x="430" y="52" width="65.8" height="15" rx="2" fill="#f59e0b" opacity="0.9"/><text x="499.8" y="63" fill="#94a3b8" font-size="10.5">0.29 · 0 %</text><text x="424" y="93" fill="#e2e8f0" font-size="11" text-anchor="end">EPIC-lite (16)</text><rect x="430" y="82" width="63.2" height="15" rx="2" fill="#94a3b8" opacity="0.9"/><text x="497.2" y="93" fill="#94a3b8" font-size="10.5">0.28 · 3 %</text><text x="424" y="123" fill="#e2e8f0" font-size="11" text-anchor="end">shared prefix</text><rect x="430" y="112" width="62.8" height="15" rx="2" fill="#94a3b8" opacity="0.9"/><text x="496.8" y="123" fill="#94a3b8" font-size="10.5">0.28 · 0 %</text><text x="424" y="153" fill="#e2e8f0" font-size="11" text-anchor="end">CacheBlend-lite 5 %</text><rect x="430" y="142" width="69.4" height="15" rx="2" fill="#2dd4bf" opacity="0.9"/><text x="503.4" y="153" fill="#94a3b8" font-size="10.5">0.31 · 5 %</text><text x="424" y="183" fill="#e2e8f0" font-size="11" text-anchor="end">CacheBlend-lite 15 %</text><rect x="430" y="172" width="84.3" height="15" rx="2" fill="#2dd4bf" opacity="0.9"/><text x="518.3" y="183" fill="#94a3b8" font-size="10.5">0.37 · 15 %</text><text x="424" y="213" fill="#e2e8f0" font-size="11" text-anchor="end">full prefill</text><rect x="430" y="202" width="88.6" height="15" rx="2" fill="#64748b" opacity="0.9"/><text x="522.6" y="213" fill="#94a3b8" font-size="10.5">0.39</text><text x="300" y="248" fill="#94a3b8" font-size="11" text-anchor="middle">bar = F1 · label = F1 and share of the context recomputed</text></svg>
<figcaption>Fixing the position recovers nothing; patching the first tokens of each passage (EPIC-lite) or a shared prefix (APE-lite) barely helps. Recomputing the 15 % of tokens whose notes drift most (CacheBlend-lite) recovers about half of the gap on HotpotQA and four fifths on 2WikiMultihopQA.</figcaption>
</figure>

What helps is recomputing tokens, chosen by how far their notes drifted: with 15 % of the context recomputed, F1 comes back to 0.41 and 0.37. That is a real saving over computing everything, but it is not free, and it does not close the gap.

The obvious objection is that a 3B model is weak, and its scores are indeed low. But the comparison is paired: same model, same questions, same tokens, only the cache differs. The drop is the cost of the reuse, and the published results on larger models point the same way.

## B1: what a passage sits behind matters a little

**Question: does a cached passage lose more when what now precedes it is text it should have read?** The passage with the answer is cached once, then placed first, after the passage it depends on (the one that names who or what the question is about), or after unrelated passages.

**Answer: a little, and only as a trend.** Placed first, it lost nothing. After the passage it depends on, or a related one, it lost 0.05 to 0.07 F1; unrelated passages in between changed nothing. The difference is not large enough to survive the correction for the number of comparisons I made, so I read it as the direction the mechanism predicts, not as a result.

## B2: few-shot examples are where it breaks

**Question: what happens when the cached pieces are the worked examples of a few-shot prompt?** The test is [TREC](https://cogcomp.seas.upenn.edu/Data/QA/QC/), classifying questions into six types ("is this asking for a number, a place, a person…"), with 16 or 32 examples in the prompt, each cached on its own, in three different orders.

**Answer: accuracy collapses, from 0.80 to 0.36 with 16 examples and from 0.86 to 0.24 with 32, and the model stops answering in the format the examples teach.** What brings it back is giving every example the same start: caching each one after the task instruction keeps 0.75 and 0.73.

<figure class="pfx-fig">
<svg viewBox="0 0 600 305" role="img" aria-label="Accuracy on TREC question classification with 16 and 32 examples cached one by one: pasting them drops accuracy from 0.80 to 0.36 and from 0.86 to 0.24, while caching each example after the task instruction keeps 0.75 and 0.73." xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,system-ui,sans-serif"><line x1="70" y1="230" x2="580" y2="230" stroke="rgba(255,255,255,0.06)"/><text x="62" y="234" fill="#94a3b8" font-size="11" text-anchor="end">0.00</text><line x1="70" y1="187.5" x2="580" y2="187.5" stroke="rgba(255,255,255,0.06)"/><text x="62" y="191.5" fill="#94a3b8" font-size="11" text-anchor="end">0.25</text><line x1="70" y1="145.0" x2="580" y2="145.0" stroke="rgba(255,255,255,0.06)"/><text x="62" y="149.0" fill="#94a3b8" font-size="11" text-anchor="end">0.50</text><line x1="70" y1="102.5" x2="580" y2="102.5" stroke="rgba(255,255,255,0.06)"/><text x="62" y="106.5" fill="#94a3b8" font-size="11" text-anchor="end">0.75</text><line x1="70" y1="60.0" x2="580" y2="60.0" stroke="rgba(255,255,255,0.06)"/><text x="62" y="64.0" fill="#94a3b8" font-size="11" text-anchor="end">1.00</text><text x="200" y="250" fill="#e2e8f0" font-size="12" text-anchor="middle">16 demos</text><rect x="100" y="94.0" width="32" height="136.0" rx="2" fill="#64748b"/><text x="116" y="89.0" fill="#94a3b8" font-size="10" text-anchor="middle">0.80</text><rect x="142" y="168.8" width="32" height="61.2" rx="2" fill="#f59e0b"/><text x="158" y="163.8" fill="#94a3b8" font-size="10" text-anchor="middle">0.36</text><rect x="184" y="149.6" width="32" height="80.4" rx="2" fill="#94a3b8"/><text x="200" y="144.6" fill="#94a3b8" font-size="10" text-anchor="middle">0.47</text><rect x="226" y="110.7" width="32" height="119.3" rx="2" fill="#5eead4"/><text x="242" y="105.7" fill="#94a3b8" font-size="10" text-anchor="middle">0.70</text><rect x="268" y="102.3" width="32" height="127.7" rx="2" fill="#2dd4bf"/><text x="284" y="97.3" fill="#94a3b8" font-size="10" text-anchor="middle">0.75</text><text x="460" y="250" fill="#e2e8f0" font-size="12" text-anchor="middle">32 demos</text><rect x="360" y="84.0" width="32" height="146.0" rx="2" fill="#64748b"/><text x="376" y="79.0" fill="#94a3b8" font-size="10" text-anchor="middle">0.86</text><rect x="402" y="188.5" width="32" height="41.5" rx="2" fill="#f59e0b"/><text x="418" y="183.5" fill="#94a3b8" font-size="10" text-anchor="middle">0.24</text><rect x="444" y="179.2" width="32" height="50.8" rx="2" fill="#94a3b8"/><text x="460" y="174.2" fill="#94a3b8" font-size="10" text-anchor="middle">0.30</text><rect x="486" y="119.0" width="32" height="111.0" rx="2" fill="#5eead4"/><text x="502" y="114.0" fill="#94a3b8" font-size="10" text-anchor="middle">0.65</text><rect x="528" y="106.2" width="32" height="123.8" rx="2" fill="#2dd4bf"/><text x="544" y="101.2" fill="#94a3b8" font-size="10" text-anchor="middle">0.73</text><rect x="70" y="257" width="10" height="10" fill="#64748b"/><text x="85" y="266" fill="#e2e8f0" font-size="11">full prefill</text><rect x="245" y="257" width="10" height="10" fill="#f59e0b"/><text x="260" y="266" fill="#e2e8f0" font-size="11">pasted, position fixed</text><rect x="420" y="257" width="10" height="10" fill="#94a3b8"/><text x="435" y="266" fill="#e2e8f0" font-size="11">CacheBlend-lite 15 %</text><rect x="70" y="275" width="10" height="10" fill="#5eead4"/><text x="85" y="284" fill="#e2e8f0" font-size="11">shared positions (APE-style)</text><rect x="245" y="275" width="10" height="10" fill="#2dd4bf"/><text x="260" y="284" fill="#e2e8f0" font-size="11">instruction before each demo</text><text x="16" y="145.0" fill="#94a3b8" font-size="12" text-anchor="middle" transform="rotate(-90 16 145.0)">accuracy</text></svg>
<figcaption>Pasting separately cached examples loses most of the accuracy, more with more examples; CacheBlend-lite, which helped on questions, recovers little. Caching each example after the same task instruction keeps most of it.</figcaption>
</figure>

Few-shot examples are written to be read as a sequence: each one says "here is another like the last". An example cached alone never saw the others, and loses exactly that.

## I tried to go beyond the prefix

**With the cause in hand, I tried six ideas for reusing more than the prefix. Under the criteria I had fixed before running them, none gave a usable gain except reusing the old reading, and that one only inside a boundary.** Some of the others did bring the cache closer to the true one without it showing in the answers. Everything here is one model, Qwen2.5-3B-Instruct, run in half precision (fp16) and always taking the most likely token, with the same setup as above; the full tables are in [the repo's results](https://github.com/JaviMaligno/kv-cache-beyond-prefix/blob/new-methods/RESULTS.md).

**The one that held is reusing the old reading when a block in the middle changes.** It is the real API case: instructions, a header with the date and a request ID, documents, question. The header changes on every call, and today everything behind it is recomputed. I kept the documents' notes exactly as the previous call had computed them, when they read the old header, and recomputed only the new header: 0.5 % of the context. Unlike the passages of experiment A, these were not cached alone; they had read almost the same text they now sit behind.

**A short edit that nothing depends on cost nothing I could measure, but that test alone says little.** With a header of about 30 tokens unrelated to the question, F1 was 0.450 against 0.451 for the full computation (169 questions from the two benchmarks of experiment A), and the answer was the same text in 98.8 % of them. But answering with the entire old prompt, old header included, also gave almost the same answers (F1 difference −0.007 [−0.023, +0.004], same text in 164 of 169): a date and an ID barely matter for these questions. The informative test is asking for the value that changed. There the reuse gave the new value in 199 of the 199 cases where the full computation gives it, and the old value in 0 of 199. Over six edits of the same header in a row, on 45 questions, I could detect no increase in the deviation.

**With longer edits, where the block sits and what it says matter, and my data do not separate them from its length.** Placed in the middle of the documents, an 800-token replacement still stayed within the margin I had set of ±0.03 F1 (+0.003 [0.000, +0.010], same text in 42 of 45 questions). Placed before all the documents, 200 and 800 tokens kept the same text in 29 and 30 of 45, and F1 fell by 0.082 [−0.167, −0.016] at 800. But there the old prompt itself only matched the new one in 29 of 45, so the replaced text mattered to the answer, and I cannot attribute the loss to length alone.

**It breaks when later text depends on the block.** I made the documents depend on it: a line that defines a code name they use, or that says which of the two currencies on an invoice counts. With the old reading reused, the answer that went with the old line came out in 180 of 189 valid cases (95 %), a valid case being one where the full computation follows the new line and the untouched old cache the old one. Both numbers stay visible in the documents after the edit, so what persists is the old choice between them, not a value that was deleted. Recomputing the 15 % of tokens that drift most, the fix that helped in experiment A, left 158 of 189: it corrected 23 old answers and introduced 1, mostly in one direction of the currency case (from 40 to 24 of 48). In a third family, where an early document names a person and the edit replaces the name, the old name never came out in 43 valid cases, but the model solved that task only about half the time, so I draw no conclusion from it. And 30 of the items had been used in a short pilot; without them the count is 163 of 171.

**The mechanism is already published; what I add is the boundary.** [PIE](https://arxiv.org/abs/2407.03157) corrects the positions of the cached keys after an edit in the middle of a code file, and [PatchKV](https://arxiv.org/abs/2609.26219) repairs the cache behind an edited block of the prompt. My measurement is where reusing it as it is stops being safe on this model: no measurable cost for a short edit nothing depends on, the old answer in 95 % of these cases when something does.

The other five:

| What I tried | What happened |
|---|---|
| Recomputing the upper layers of every token, instead of some tokens at every layer | At about the same cost, counted as token-layer work and not as measured time (0.167 against 0.174 of the full computation), F1 0.286 against 0.414 for recomputing 15 % of the tokens on the same cache: −0.128 [−0.197, −0.060] |
| Storing one correction per pair of passages and combining them | Added up: F1 0.001 against 0.507 for the full computation, on HotpotQA with 10 paragraphs. Averaged: the error of the cached keys and values in the upper layers came down to 0.53 and 0.63 of the uncorrected cache, but F1 (0.445 against 0.401 for plain pasting, +0.043 [−0.043, +0.132]) did not clearly move |
| Caching each passage after a generic filler paragraph, so that it has read something | Did not show a benefit: +0.019 F1 [−0.023, +0.060] over caching it alone (308 questions) |
| Letting each token attend only to its strongest links, with a proof of which rows an edit leaves untouched | 1–3 % of the work behind the edit survives; rows can be proven untouched only in the first two layers |
| Rebuilding the non-attention part of each layer (the MLP) from a few neurons | In a simplified version of the idea, on a header edit: F1 0.076 and 0.069 with two sizes of the reconstruction, against 0.547 for the full computation |

**Conclusion of this part: in these tests, what decided was what each cached piece had read, and whether that was still what sat in front of it.**

## What this means if you call models through an API

**The prefix rule is not a limitation the providers forgot to remove. It is the only reuse that gives you the same output; everything beyond it trades accuracy for speed, by an amount that depends on how much each piece needs to know what came before it.**

So the practical rules stay what the documentation says, and now they have a reason:

- **What never changes goes first**: instructions, tool definitions, reference documents. Timestamps, request IDs, the user's question and anything that changes per call go last. One changing block in front, as in my agent, invalidates everything behind it.
- **Freeze the tool definitions and serialise them the same way every time.** Some languages order JSON keys randomly, which breaks the cache without changing a word.
- **Append, don't rewrite.** Editing or summarising earlier turns resets the reuse from that point on.
- **Check that you are above the minimum** (4,096 tokens on Claude Haiku 4.5, 1,024 on OpenAI's current models) in the usage fields (`cache_read_input_tokens`, `cached_tokens`). Below it there is no error, just no discount.

If you serve your own models, reuse beyond the prefix exists today, CacheBlend in LMCache. Measure it on your own task before turning it on: in this experiment the same method recovered four fifths of the gap on one dataset and little of it on few-shot classification.

---

*Code, validation tests, raw results and the analysis: [github.com/JaviMaligno/kv-cache-beyond-prefix](https://github.com/JaviMaligno/kv-cache-beyond-prefix). One model (Qwen2.5-3B-Instruct), contexts up to about 6,000 tokens, simplified re-implementations of EPIC, APE and CacheBlend; the cost is reported as the share of tokens recomputed, not as a measured speed-up.*
