---
title: "Letting the Cache Choose the Order"
description: "Few-shot examples and retrieved documents often have no order of their own, so they can be put in the order that follows what is already cached. I measured what that costs on an open model: where the order meant nothing and the sets overlapped, three times more cached prefix with no measurable loss in mean quality; where the order carried relevance, 7.2 F1 points."
pubDate: 2026-12-29
tags: ["AI", "LLM", "Prompt Caching", "RAG", "Research"]
lang: en
translationKey: letting-the-cache-choose-the-order
heroImage: "/blog/letting-the-cache-choose-the-order.png"
repoUrl: https://github.com/JaviMaligno/kv-cache-beyond-prefix
linkedinImage: /blog/letting-the-cache-choose-the-order-fig-2.png
linkedinLinks:
  - label: "Why prompt caching only keeps the beginning"
    url: https://www.javieraguilar.ai/en/blog/why-only-the-prefix-is-cached
linkedinSummary: |
  If your prompts carry blocks with no order of their own (few-shot examples, retrieved documents, tool definitions), you can let the cache choose that order.

  Prompt caching only discounts an identical beginning. Two requests that share six of eight examples, in a different order, share nothing. Put the blocks in the order that follows what is already cached and the shared beginning grows. The idea is published. What I wanted to know was its price in answer quality.

  On one open 3B model, with examples picked by similarity and passages retrieved for news questions, reordering tripled the share of tokens served from cache (12.8 % to 42.9 %, and 6.2 % to 22.6 %). Mean quality stayed within the 2-point margin I had fixed in advance. Individual answers still changed, in both directions.

  Where the order carried relevance, it was a different story. On HotpotQA the retriever put a supporting paragraph first in 90 % of prompts. Reordering that away cost 7.2 F1 points and bought nothing, because those paragraphs hardly ever repeat across questions.

  So before reordering, two checks. Shuffle your blocks and see whether quality drops: if it does, your order is doing work. And log which blocks your requests share: with cache writes at 1.25x and reads at 0.1x the input price, caching that part of the prompt only pays above about 22 % hits.
---

<style>
.cco-fig { margin: 2rem 0; }
.cco-fig svg { width: 100%; height: auto; background: #1a1a24; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; }
.cco-fig figcaption { margin-top: 0.6rem; font-size: 0.9rem; color: #94a3b8; line-height: 1.5; }
.cco-short { margin: 1.5rem 0 2rem; padding: 1rem 1.25rem; border: 1px solid rgba(45,212,191,0.35); border-radius: 8px; background: rgba(45,212,191,0.06); }
.cco-short p { margin: 0 0 0.5rem; }
.cco-short ul { margin: 0; }
.cco-a { animation: cco-a 8s ease-in-out infinite; }
.cco-b { animation: cco-a 8s ease-in-out infinite; }
.cco-c { animation: cco-c 8s ease-in-out infinite; }
.cco-e { animation: cco-e 8s ease-in-out infinite; }
.cco-s1 { animation: cco-out 8s ease-in-out infinite; }
.cco-s2 { opacity: 0; animation: cco-in 8s ease-in-out infinite; }
@keyframes cco-a { 0%, 25% { transform: translateX(0); } 42%, 88% { transform: translateX(-144px); } 100% { transform: translateX(0); } }
@keyframes cco-c { 0%, 25% { transform: translateX(0); } 42%, 88% { transform: translateX(72px); } 100% { transform: translateX(0); } }
@keyframes cco-e { 0%, 25% { transform: translateX(0); } 42%, 88% { transform: translateX(216px); } 100% { transform: translateX(0); } }
@keyframes cco-out { 0%, 30% { opacity: 1; } 42%, 88% { opacity: 0; } 96%, 100% { opacity: 1; } }
@keyframes cco-in { 0%, 30% { opacity: 0; } 42%, 88% { opacity: 1; } 96%, 100% { opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .cco-a, .cco-b, .cco-c, .cco-e, .cco-s1, .cco-s2 { animation: none; } }
</style>

In [Why Prompt Caching Only Keeps the Beginning](/en/blog/why-only-the-prefix-is-cached) I explained why every LLM API reuses only an identical beginning of your prompt: what is cached are the notes the model took while reading, and each note depends on everything read before it. Change one block near the top and everything after it is read and billed again.

That rule has an awkward consequence for blocks that have no order of their own. A [few-shot](https://en.wikipedia.org/wiki/Few-shot_learning) prompt that picks eight worked examples per question, or a [RAG](https://en.wikipedia.org/wiki/Retrieval-augmented_generation) prompt that pastes the ten passages a search returned, sends many of the same blocks again and again, each time in a different order. To the cache, a different order is a different prompt. The obvious fix is to put the blocks in whatever order follows what is already cached. **The fix is not new. What I wanted to know is what it costs in answers, so I measured it.**

<div class="cco-short">
<p><strong>The short version</strong></p>
<ul>
<li><strong>Blocks with no order of their own can follow the cache.</strong> Reordering few-shot examples, retrieved documents or tool definitions so they match an already cached beginning is published work, not mine.</li>
<li><strong>Where the order meant nothing and the sets overlapped, it was close to free.</strong> On one open 3B model, the share of those tokens served from cache went from 12.8 % to 42.9 % (few-shot) and from 6.2 % to 22.6 % (news questions), and mean quality stayed within the 2-point margin I fixed in advance. Individual answers still changed, in both directions.</li>
<li><strong>Where the order carried relevance, it cost 7.2 F1 points</strong>, and bought nothing, because nothing repeated.</li>
<li><strong>Before reordering, check two things:</strong> whether your current order is worth anything, and whether your requests share enough blocks to clear about 22 % hits.</li>
</ul>
</div>

## Why the order decides what you pay

**The cache reuses a prompt only up to the first block that differs, so the same blocks in a different order are reused only up to the first block out of place.** Here is the mechanism with two requests. The first one is already cached. The second shares three of its four examples, but the application puts them in its own order, so only the instructions match. Put the same four blocks in the order of the cached path and three of them come from the cache.

<figure class="cco-fig">
<svg viewBox="0 0 600 270" role="img" aria-label="Two requests share three of four examples. In the application's order only the instructions come from the cache; reordered to follow the cached request, the instructions and three examples do." font-family="Inter,system-ui,sans-serif">
<text x="10" y="40" fill="#e2e8f0" font-size="12" font-weight="600">Request 1</text>
<text x="10" y="56" fill="#94a3b8" font-size="10.5">already cached</text>
<g font-size="12" text-anchor="middle">
<rect x="150" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="182" y="51" fill="#e2e8f0">instr.</text>
<rect x="222" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="254" y="51" fill="#e2e8f0">A</text>
<rect x="294" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="326" y="51" fill="#e2e8f0">B</text>
<rect x="366" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="398" y="51" fill="#e2e8f0">C</text>
<rect x="438" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="470" y="51" fill="#e2e8f0">D</text>
<rect x="510" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="542" y="51" fill="#e2e8f0">question</text>
</g>
<text x="10" y="130" fill="#e2e8f0" font-size="12" font-weight="600">Request 2</text>
<text x="10" y="146" fill="#94a3b8" font-size="10.5">A, B, C and a new E</text>
<g font-size="12" text-anchor="middle">
<rect x="150" y="120" width="64" height="34" rx="5" fill="#242433" stroke="#64748b"/><text x="182" y="141" fill="#e2e8f0">instr.</text>
<g class="cco-e"><rect x="222" y="120" width="64" height="34" rx="5" fill="rgba(245,158,11,0.16)" stroke="#f59e0b"/><text x="254" y="141" fill="#fbbf24">E</text></g>
<g class="cco-c"><rect x="294" y="120" width="64" height="34" rx="5" fill="#242433" stroke="#64748b"/><text x="326" y="141" fill="#e2e8f0">C</text></g>
<g class="cco-a"><rect x="366" y="120" width="64" height="34" rx="5" fill="#242433" stroke="#64748b"/><text x="398" y="141" fill="#e2e8f0">A</text></g>
<g class="cco-b"><rect x="438" y="120" width="64" height="34" rx="5" fill="#242433" stroke="#64748b"/><text x="470" y="141" fill="#e2e8f0">B</text></g>
<rect x="510" y="120" width="64" height="34" rx="5" fill="#242433" stroke="#64748b"/><text x="542" y="141" fill="#e2e8f0">question</text>
</g>
<g class="cco-s1">
<rect x="150" y="166" width="64" height="6" rx="3" fill="#2dd4bf"/>
<text x="150" y="196" fill="#5eead4" font-size="12" font-weight="600">Application's order: only the instructions come from the cache.</text>
<text x="150" y="214" fill="#94a3b8" font-size="11">C comes before A, so the match stops at the second block.</text>
</g>
<g class="cco-s2">
<rect x="150" y="166" width="280" height="6" rx="3" fill="#2dd4bf"/>
<text x="150" y="196" fill="#5eead4" font-size="12" font-weight="600">Cache's order: instructions, A, B and C come from the cache.</text>
<text x="150" y="214" fill="#94a3b8" font-size="11">Only E and the question are computed. Same blocks, another order.</text>
</g>
<text x="10" y="252" fill="#64748b" font-size="10">The teal bar is the part of request 2 served from the cache.</text>
</svg>
<figcaption>The same four blocks, two orders. Following the cached request turns one reused block into four, without changing which examples the model sees; the only thing that can change is the answer, because the model reads them in another order.</figcaption>
</figure>

**Whether that is worth doing depends on how often it hits.** On [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) and on [OpenAI's](https://developers.openai.com/api/docs/guides/prompt-caching) current models, writing a token to the cache costs 1.25 times the normal input price (5-minute and 30-minute lifetimes respectively), and reading it back costs 0.1 times on most models. If a share $h$ of a region's tokens comes from the cache and the rest is written, caching that region costs $0.1\,h + 1.25\,(1-h)$ times the price of not caching it. That is below 1 only when

$$h > \frac{1.25 - 1}{1.25 - 0.1} \approx 21.7\,\%$$

**Conclusion of this part: caching a region that hits less than about 22 % of the time costs more than not caching it.** That number comes back at the end.

## The idea is published; its price was not

**Three recent papers reorder prompt blocks to follow the cache.** [CacheWeaver](https://arxiv.org/abs/2606.19667) keeps a prefix tree of recently served evidence orders and walks it greedily to order the next request's documents. [ContextPilot](https://arxiv.org/abs/2511.03475) reorders and de-duplicates context blocks to maximise reuse and adds short annotations to keep answer quality. [KaleidoKV](https://arxiv.org/abs/2611.19253) rearranges the evidence across a batch of offline RAG questions so that more of them share a prefix. [RAGCache](https://arxiv.org/abs/2404.12457), often cited next to them, does something else: its cache keeps the documents in the retriever's order, and what it reorders is the queue of requests.

What I did not find was a measurement of the cost where the order is known to matter. The published quality checks are averages; none counts how many individual answers change, and none tests few-shot prompts built the usual way, with the most similar example placed last, next to the question. **That is what I measured.**

## The experiment

**Every prompt was computed in full and exactly; the only thing that changed between versions was the order of the same blocks.** Unlike the experiments in [the previous article](/en/blog/why-only-the-prefix-is-cached), nothing is approximated, so any change in the answer is the effect of the order alone. The model is [Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct), a small open model, in half precision and always taking the most likely token, on two of [Kaggle](https://www.kaggle.com/docs/notebooks)'s free GPUs.

Five settings, 4,650 questions in all:

| Setting | The blocks | The application's order | Questions |
|---|---|---|---|
| [TREC](https://cogcomp.seas.upenn.edu/Data/QA/QC/) few-shot, 8 of 64 | 8 worked examples of classifying a question into one of six types, picked from a pool of 64 by embedding similarity (about 125 tokens in all) | Most similar example last | 1,500 |
| TREC few-shot, 16 of 256 | 16 examples from a pool of 256 (about 250 tokens) | Most similar example last | 1,500 |
| [MultiHopRAG](https://arxiv.org/abs/2401.15391) | 10 passages retrieved with [BM25](https://en.wikipedia.org/wiki/Okapi_BM25), the classic keyword-matching search score, from 7,395 passages of news articles (about 2,100 tokens) | Best BM25 score first | 850 |
| [HotpotQA](https://hotpotqa.github.io/) distractor | Each question's own 10 Wikipedia paragraphs: 2 that support the answer and 8 distractors (about 1,400 tokens) | Best BM25 score first, within the ten | 500 |
| [LongBench](https://github.com/THUDM/LongBench) | 6,000-token contexts of multi-hop questions, with no ranking | The dataset's order | 300 |

For each question I computed the answer with up to seven orders of the same blocks:

- **the application's order** (above), the reference;
- **the cache's order**, the main test: the longest path of already cached blocks, as a cache that follows its own contents would choose it, then the rest by popularity;
- **a content-hash order**: the blocks sorted by a hash of their text, which needs no memory of what is cached;
- **a popularity order**: most frequently used blocks first;
- **"pinned"**: the popularity order with the most relevant block moved back next to the question;
- **two random orders**, to see how much answers move when the order changes for no reason at all.

To know how much each order would hit, I replayed each stream of requests through a simulated prefix cache, where an entry expires 200 requests after its last use. **The hit rate is the share of example or passage tokens that would come from the cache**: a count of tokens, not a timing. The questions I evaluated are the last ones of each stream, so the cache was already warm.

The quality measure is accuracy on TREC (the share of questions classified correctly) and [F1](https://en.wikipedia.org/wiki/F-score) on the QA sets (the word overlap between the answer and the correct one), both in points from 0 to 100. Before running anything I fixed the rule: **reordering is acceptable if the paired 95 % [bootstrap](https://en.wikipedia.org/wiki/Bootstrapping_(statistics)) interval of the quality change stays above −2 points.**

## Where the order meant nothing: three times the reuse, the same mean quality

**With eight examples, following the cache raised the cached share of the examples from 12.8 % to 42.9 %, and accuracy did not fall: it went from 70.1 % of questions right to 72.3 %, a change of +2.2 points [+0.3, +4.0].** That clears the margin. The rise itself says less about the cache than about the reference: the application's "most similar last" order was not helping, since the two random orders scored about as well.

**On MultiHopRAG, the cached share of the passages went from 6.2 % to 22.6 %, and F1 moved +1.3 points [−0.5, +3.1] from 56.1.** It also clears the margin.

**With sixteen examples the result is inconclusive.** The cached share went from 4.1 % to 20.0 % and accuracy moved −0.6 points [−2.3, +1.2] from 79.4 %: the interval admits a loss larger than the margin as well as a small gain.

**Mean quality is not the same as the same answers.** With eight examples, the cache's order turned 117 wrong answers right and 84 right answers wrong, out of 1,500. On MultiHopRAG, F1 rose on 39 questions and fell on 27, out of 850. That much movement is normal for this model: two random orders already disagree on 218 of the 1,500 TREC answers (14.5 %). But my data do not show that the cache's order changes no more answers than a random one does, so I do not claim it. If your application needs the same answer every time it sees the same blocks, any reordering is a change you will see.

<figure class="cco-fig">
<svg viewBox="0 0 600 400" role="img" aria-label="Per setting, hit rate bought and quality change with 95 percent intervals: TREC with 8 examples goes from 12.8 to 42.9 percent of tokens cached with +2.2 accuracy points; TREC with 16 examples from 4.1 to 20.0 percent, −0.6 points, inconclusive; MultiHopRAG from 6.2 to 22.6 percent, +1.3 F1; HotpotQA buys 0.07 percent and loses 7.2 F1." font-family="Inter,system-ui,sans-serif">
<text x="270.0" y="26" text-anchor="middle" fill="#e2e8f0" font-size="11.5" font-weight="600">Tokens served from cache</text>
<text x="495.0" y="26" text-anchor="middle" fill="#e2e8f0" font-size="11.5" font-weight="600">Quality change vs the app's order</text>
<line x1="178.0" y1="52" x2="178.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="178.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">0 %</text>
<line x1="214.8" y1="52" x2="214.8" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="214.8" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">10 %</text>
<line x1="251.6" y1="52" x2="251.6" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="251.6" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">20 %</text>
<line x1="288.4" y1="52" x2="288.4" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="288.4" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">30 %</text>
<line x1="325.2" y1="52" x2="325.2" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="325.2" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">40 %</text>
<line x1="362.0" y1="52" x2="362.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="362.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">50 %</text>
<line x1="402.0" y1="52" x2="402.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="402.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">−12.0</text>
<line x1="433.0" y1="52" x2="433.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="433.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">−9.0</text>
<line x1="464.0" y1="52" x2="464.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="464.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">−6.0</text>
<line x1="495.0" y1="52" x2="495.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="495.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">−3.0</text>
<line x1="526.0" y1="52" x2="526.0" y2="296" stroke="rgba(255,255,255,0.25)"/>
<text x="526.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">0</text>
<line x1="557.0" y1="52" x2="557.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="557.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">+3.0</text>
<line x1="588.0" y1="52" x2="588.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="588.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">+6.0</text>
<line x1="257.856" y1="52" x2="257.856" y2="296" stroke="#f59e0b" stroke-dasharray="4 4" stroke-width="1.3"/>
<text x="261.856" y="62" fill="#fbbf24" font-size="10">break-even 21.7 %</text>
<line x1="505.3333333333333" y1="52" x2="505.3333333333333" y2="296" stroke="#f59e0b" stroke-dasharray="4 4" stroke-width="1.3"/>
<text x="501.3333333333333" y="62" text-anchor="end" fill="#fbbf24" font-size="10">−2 margin</text>
<text x="10" y="89" fill="#e2e8f0" font-size="12" font-weight="600">TREC few-shot</text>
<text x="10" y="104" fill="#94a3b8" font-size="10.5">8 of 64 examples</text>
<line x1="225.104" y1="92" x2="335.87199999999996" y2="92" stroke="#64748b" stroke-width="2"/>
<circle cx="225.104" cy="92" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="335.87199999999996" cy="92" r="5.5" fill="#2dd4bf"/>
<text x="225.104" y="82" text-anchor="middle" fill="#94a3b8" font-size="10">12.8</text>
<rect x="320.7" y="71.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="335.87199999999996" y="82" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">42.9</text>
<line x1="529.1" y1="92" x2="567.3333333333334" y2="92" stroke="#2dd4bf" stroke-width="3" stroke-linecap="round"/>
<circle cx="548.7333333333333" cy="92" r="5.5" fill="#2dd4bf"/>
<rect x="506.1" y="71.5" width="85.2" height="14.5" fill="#1a1a24"/><text x="548.7333333333333" y="82" text-anchor="middle" fill="#2dd4bf" font-size="10.5" font-weight="600">+2.2 accuracy</text>
<text x="10" y="147" fill="#e2e8f0" font-size="12" font-weight="600">TREC few-shot</text>
<text x="10" y="162" fill="#94a3b8" font-size="10.5">16 of 256 examples</text>
<line x1="193.088" y1="150" x2="251.6" y2="150" stroke="#64748b" stroke-width="2"/>
<circle cx="193.088" cy="150" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="251.6" cy="150" r="5.5" fill="#2dd4bf"/>
<text x="193.088" y="140" text-anchor="middle" fill="#94a3b8" font-size="10">4.1</text>
<rect x="236.4" y="129.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="251.6" y="140" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">20.0</text>
<line x1="502.23333333333335" y1="150" x2="538.4" y2="150" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>
<circle cx="519.8" cy="150" r="5.5" fill="#94a3b8"/>
<rect x="477.2" y="129.5" width="85.2" height="14.5" fill="#1a1a24"/><text x="519.8" y="140" text-anchor="middle" fill="#e2e8f0" font-size="10.5" font-weight="600">−0.6 accuracy</text>
<text x="10" y="205" fill="#e2e8f0" font-size="12" font-weight="600">MultiHopRAG</text>
<text x="10" y="220" fill="#94a3b8" font-size="10.5">10 retrieved passages</text>
<line x1="200.816" y1="208" x2="261.168" y2="208" stroke="#64748b" stroke-width="2"/>
<circle cx="200.816" cy="208" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="261.168" cy="208" r="5.5" fill="#2dd4bf"/>
<text x="200.816" y="198" text-anchor="middle" fill="#94a3b8" font-size="10">6.2</text>
<rect x="246.0" y="187.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="261.168" y="198" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">22.6</text>
<line x1="520.8333333333334" y1="208" x2="558.0333333333333" y2="208" stroke="#2dd4bf" stroke-width="3" stroke-linecap="round"/>
<circle cx="539.4333333333334" cy="208" r="5.5" fill="#2dd4bf"/>
<rect x="515.1" y="187.5" width="48.6" height="14.5" fill="#1a1a24"/><text x="539.4333333333334" y="198" text-anchor="middle" fill="#2dd4bf" font-size="10.5" font-weight="600">+1.3 F1</text>
<text x="10" y="263" fill="#e2e8f0" font-size="12" font-weight="600">HotpotQA</text>
<text x="10" y="278" fill="#94a3b8" font-size="10.5">10 paragraphs, BM25 order</text>
<line x1="178.0" y1="266" x2="178.2576" y2="266" stroke="#64748b" stroke-width="2"/>
<circle cx="178.0" cy="266" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="178.2576" cy="266" r="5.5" fill="#2dd4bf"/>
<text x="190.0" y="270" fill="#94a3b8" font-size="10">0 → 0.07</text>
<line x1="416.4666666666667" y1="266" x2="485.7" y2="266" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>
<circle cx="451.6" cy="266" r="5.5" fill="#f59e0b"/>
<rect x="427.3" y="245.5" width="48.6" height="14.5" fill="#1a1a24"/><text x="451.6" y="256" text-anchor="middle" fill="#f59e0b" font-size="10.5" font-weight="600">−7.2 F1</text>
<circle cx="16" cy="352" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/><text x="26" y="356" fill="#94a3b8" font-size="10.5">application's order</text>
<circle cx="166" cy="352" r="5.5" fill="#2dd4bf"/><text x="176" y="356" fill="#94a3b8" font-size="10.5">cache-chosen order</text>
<line x1="10" y1="372" x2="26" y2="372" stroke="#2dd4bf" stroke-width="3" stroke-linecap="round"/><text x="31" y="376" fill="#94a3b8" font-size="10.5">meets the margin</text>
<line x1="134.6" y1="372" x2="150.6" y2="372" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/><text x="155.6" y="376" fill="#94a3b8" font-size="10.5">inconclusive</text>
<line x1="236.79999999999998" y1="372" x2="252.79999999999998" y2="372" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/><text x="257.79999999999995" y="376" fill="#94a3b8" font-size="10.5">loses</text>
<text x="495.0" y="330" text-anchor="middle" fill="#64748b" font-size="9.5">points of accuracy or F1</text>
<text x="270.0" y="330" text-anchor="middle" fill="#64748b" font-size="9.5">HotpotQA: content-hash order (nothing to reuse)</text>
</svg>
<figcaption>Where the blocks have no useful order and the sets overlap (top three rows), the cache-chosen order bought three times more cached tokens with no measurable loss in mean quality; where the order carried relevance and nothing repeats (HotpotQA), it cost 7.2 F1 points for almost no reuse. Bars are paired 95 % intervals; hit rates are simulated, cache entries expiring 200 requests after last use.</figcaption>
</figure>

## Where the order carried relevance: 7.2 points, for nothing

**On HotpotQA the application's order was doing real work, and every order that discarded it lost.** Ranking each question's ten paragraphs by BM25 put a supporting paragraph first in 448 of 500 prompts, against 97 of 500 in the dataset's own order, and both supporting paragraphs in the first two positions in 187 prompts, against 9. The content-hash order lost 7.2 F1 points [−10.6, −3.9] (from 60.6) and 7.6 exact-match points; the pinned order lost 5.6, and the two random orders 4.5 and 6.7.

**And there was nothing to buy.** The paragraphs of different HotpotQA questions hardly ever repeat, so the hash order would have served 0.07 % of their tokens from the cache. All of the loss, none of the gain.

The obvious objection is that HotpotQA is unfair to the cache, since nothing repeats there. That is the point of including it: it is what open-domain retrieval over a large corpus looks like, and in that situation the only effect reordering can have is on the answers. On the LongBench contexts, where the order carried no ranking, the hash order moved F1 by −0.2 points [−4.4, +3.9]: too few questions to say anything either way.

**Conclusion of this part: a ranked order is information, and reordering throws it away.** Whether that costs anything depends on how good the ranking was.

## Two middle ways, and a habit that did not hold up

**Moving the most relevant example back next to the question reduced how many answers changed, at a cost in hits.** With eight examples, the pinned order changed the answer, against the application's order, on 10.8 % of questions instead of 16.3 % for plain popularity, and its cached share fell from 30.6 % to 26.3 %. With sixteen examples, 11.9 % instead of 14.0 %, for 10.7 % hits instead of 11.7 %. On MultiHopRAG it did not reduce the changes (15.2 % against 14.0 %).

**Sorting by a hash of the content gives part of the gain with no state at all.** It needs no record of what is cached, only that every request uses the same sort. It reached 28.0 % hits on eight examples (against 42.9 % following the cache) and 12.2 % on MultiHopRAG (against 22.6 %): between a third and a half of the gain, depending on the setting.

```python
import hashlib

# Blocks with no order of their own, sorted the same way in every request
blocks.sort(key=lambda text: hashlib.sha1(text.encode()).hexdigest())
```

**"Most similar example last" showed no consistent advantage.** It is a common habit in few-shot prompts. Against the average of the two random orders it scored −1.5 points [−3.1, +0.03] with eight examples and +1.1 [−0.4, +2.5] with sixteen. On this model and this task, it was not the order that mattered.

## How much it buys depends on your traffic

**The hit rates above are one scenario, and the same reordering buys very different amounts under another.** In the simulation an entry lives for 200 requests after its last use. On the same MultiHopRAG questions, with entries that expire after 20 requests the cache's order lifts the cached share from 1.8 % to 10.0 %; with entries that never expire, from 30.7 % to 49.9 %. (At each of those lifetimes the cache would choose different orders, so the quality results above hold for the 200-request scenario only.)

<figure class="cco-fig">
<svg viewBox="0 0 600 230" role="img" aria-label="MultiHopRAG hit rate with the application's order and the cache-chosen order at three cache lifetimes: 1.8 to 10.0 percent when entries expire after 20 requests, 6.2 to 22.6 percent after 200, 30.7 to 49.9 percent when they never expire; the break-even for caching is 21.7 percent." font-family="Inter,system-ui,sans-serif">
<text x="382.5" y="26" text-anchor="middle" fill="#e2e8f0" font-size="11.5" font-weight="600">MultiHopRAG: share of passage tokens served from cache</text>
<line x1="190.0" y1="44" x2="190.0" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="190.0" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">0 %</text>
<line x1="254.16666666666669" y1="44" x2="254.16666666666669" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="254.16666666666669" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">10 %</text>
<line x1="318.33333333333337" y1="44" x2="318.33333333333337" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="318.33333333333337" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">20 %</text>
<line x1="382.5" y1="44" x2="382.5" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="382.5" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">30 %</text>
<line x1="446.6666666666667" y1="44" x2="446.6666666666667" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="446.6666666666667" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">40 %</text>
<line x1="510.8333333333333" y1="44" x2="510.8333333333333" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="510.8333333333333" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">50 %</text>
<line x1="575.0" y1="44" x2="575.0" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="575.0" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">60 %</text>
<line x1="329.2416666666667" y1="44" x2="329.2416666666667" y2="185" stroke="#f59e0b" stroke-dasharray="4 4" stroke-width="1.3"/>
<text x="333.2416666666667" y="54" fill="#fbbf24" font-size="10">break-even 21.7 %</text>
<text x="10" y="84" fill="#e2e8f0" font-size="11.5">expire after 20 requests</text>
<line x1="201.3575" y1="80" x2="253.91" y2="80" stroke="#64748b" stroke-width="2"/>
<circle cx="201.3575" cy="80" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="253.91" cy="80" r="5.5" fill="#2dd4bf"/>
<text x="201.3575" y="70" text-anchor="middle" fill="#94a3b8" font-size="10">1.8</text>
<rect x="238.7" y="59.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="253.91" y="70" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">10.0</text>
<text x="10" y="129" fill="#e2e8f0" font-size="11.5">expire after 200 requests</text>
<line x1="229.78333333333333" y1="125" x2="334.82416666666666" y2="125" stroke="#64748b" stroke-width="2"/>
<circle cx="229.78333333333333" cy="125" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="334.82416666666666" cy="125" r="5.5" fill="#2dd4bf"/>
<text x="229.78333333333333" y="115" text-anchor="middle" fill="#94a3b8" font-size="10">6.2</text>
<rect x="319.6" y="104.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="334.82416666666666" y="115" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">22.6</text>
<text x="10" y="174" fill="#e2e8f0" font-size="11.5">never expire</text>
<line x1="386.9275" y1="170" x2="510.4483333333333" y2="170" stroke="#64748b" stroke-width="2"/>
<circle cx="386.9275" cy="170" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="510.4483333333333" cy="170" r="5.5" fill="#2dd4bf"/>
<text x="386.9275" y="160" text-anchor="middle" fill="#94a3b8" font-size="10">30.7</text>
<rect x="495.3" y="149.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="510.4483333333333" y="160" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">49.9</text>
<circle cx="16" cy="218" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/><text x="26" y="222" fill="#94a3b8" font-size="10.5">application's order</text>
<circle cx="186" cy="218" r="5.5" fill="#2dd4bf"/><text x="196" y="222" fill="#94a3b8" font-size="10.5">cache-chosen order</text>
</svg>
<figcaption>The same reordering on the same questions buys very different amounts depending on how much traffic reaches the cache before entries expire. Only above the dashed line does caching this region cost less than not caching it, with a write at 1.25× and a read at 0.1× the input price.</figcaption>
</figure>

**Conclusion of this part: whether reordering pays depends less on the policy than on how many requests reach the cache while their blocks are still in it.** In the 200-request scenario, the application's order is below the 21.7 % break-even on every setting; following the cache lifts the eight-example prompts well above it (42.9 %) and leaves MultiHopRAG right at it (22.6 %).

## What I would do with my own prompts

**Before reordering anything, I would check two things.**

1. **Is my current order worth anything?** Run the same questions with the blocks shuffled and compare. If quality drops, as with the BM25 ranking on HotpotQA, the order is carrying information: keep it, or at least keep the most relevant block where the model expects it. If nothing moves, the order is free to give away.
2. **Do my requests share blocks?** Log which blocks each request uses and replay them through a simple prefix cache with the lifetime your provider gives you. If the hit rate stays under about 22 %, and your provider charges for cache writes, caching that region costs more than it saves, whatever the order.

If both answers are favourable, sorting the blocks by a hash of their content is the step that needs no infrastructure, and following the cache is the step that buys the rest. Either way, the change shows up in individual answers before it shows up in the mean.

## Limits

- One model (Qwen2.5-3B-Instruct, half precision, always the most likely token) and one stream of requests per setting.
- The hit rates are simulated shares of example or passage tokens, at one cache lifetime, counting whole blocks only: no shared instructions, no partial blocks, no lookup time. Nothing was timed.
- The TREC examples are short: the whole example region is about 125 or 250 tokens, below any provider's minimum cacheable size. What transfers is the share and the quality effect, not the bill of this exact prompt.
- On HotpotQA, the run's popularity and cache orders were by mistake copies of the hash order, so there only the hash, pinned and random orders are distinct comparisons. Real popularity orders would have hit 0.12 % of the tokens: it changes nothing in the reading.
- The five main comparisons are not corrected for multiplicity. At 99 % the two that meet the margin still clear −2, but the eight-example interval then includes zero.
- I did not test tool definitions, which are the third kind of block with no order of their own.

---

*Code, the cache simulation, raw results and the full analysis, including every order's hit rate and quality change: [github.com/JaviMaligno/kv-cache-beyond-prefix](https://github.com/JaviMaligno/kv-cache-beyond-prefix) ([results of this experiment](https://github.com/JaviMaligno/kv-cache-beyond-prefix/blob/new-methods/RESULTS.md#j--quality-cost-of-a-cache-chosen-order-2026-12-03-1503-min)). The background on what the cache stores and why only the prefix is reused is in [Why Prompt Caching Only Keeps the Beginning](/en/blog/why-only-the-prefix-is-cached).*
