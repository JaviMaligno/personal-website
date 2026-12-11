---
title: "The Memory Learned the Shape, Not the Fact"
description: "A recent paper trains a small model to be an agent's memory. I rebuilt it on my own blog and tested the arm the paper leaves out: the protocol around the memory does most of the work, a memory in weights recalls one fact in four and invents the rest, and when a fact changes, retraining does not erase the old one."
pubDate: 2027-01-08
tags: ["AI", "Agents", "Memory", "Fine-Tuning", "Evaluation"]
lang: en
translationKey: memory-learns-the-shape
heroImage: "/blog/memory-learns-the-shape.png"
repoUrl: https://github.com/JaviMaligno/personal-website/tree/main/experiments/memory-as-a-model
linkedinLinks:
  - label: "Quek et al., MeMo: Memory as a Model (arXiv)"
    url: "https://arxiv.org/abs/2605.15156"
  - label: "Compact or Look It Up"
    url: "https://javieraguilar.ai/en/blog/compact-or-look-it-up"
linkedinSummary: |
  A small model fine-tuned on your documents, answering an agent's questions instead of a search index: that is the idea of "memory as a model", and a May paper reports it beating retrieval.

  I rebuilt it on my own blog, 102 articles, and added the comparison the paper leaves out: the same question-asking protocol over a plain keyword index.

  The protocol did most of the work. Over plain BM25 it answered 94% of my questions; with a 1.5B memory trained on 15,000 question-answer pairs from the same articles, 23%.

  The trained memory learned how answers look, not what they say. Asked how many days a bug lasted, it had been trained on "53 days" and answered 43, 49 and 19. Asked about things that are not in the blog, it invented an answer 99% of the time, and the agent believed it.

  And when I changed facts in the articles, rebuilding the index gave the new value 93% of the time. Retraining the memory, at best 57%.

  Where the documents fit in a search index, put them there.
---

<style>
.mm-fig { margin: 2rem 0; }
.mm-fig svg { width: 100%; height: auto; background: #1a1a24; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; }
.mm-fig figcaption { margin-top: 0.6rem; font-size: 0.9rem; color: #94a3b8; line-height: 1.5; }
table td:first-child, table td:first-child code { white-space: nowrap; word-break: keep-all; }
table td:not(:first-child), table th:not(:first-child) { white-space: normal !important; }
</style>

An agent that works on a project for months has to remember things it can no longer keep in its context: decisions, numbers, what changed last week. The usual answers are to search the documents when it needs them, or to keep notes. In May a team proposed a third: train a small model on the documents and let the agent ask it questions, as it would ask a colleague who has read everything.

The paper is [MeMo: Memory as a Model](https://arxiv.org/abs/2605.15156) (Quek et al., 2026). A large model, the **executive**, never sees the documents. It asks a small fine-tuned model, the **memory**, up to 16 sub-questions in three stages (anchor the topic, identify the entity, find the answer) and composes the final answer from the replies. The memory learns the documents from synthetic question-answer pairs that a generator model distils from them. On three benchmarks it beats the retrieval baselines.

I have written before about [memories that were true when written and expired on their own](/en/blog/the-memory-that-was-true) and about [whether an agent should compact its history or search it](/en/blog/compact-or-look-it-up). A memory in weights is the far end of that line: nothing to search, nothing to read, the facts are in the parameters. So I rebuilt it and asked it the questions that matter for an agent's memory.

## What the paper's own tables already say

**The retrieval baselines never get the protocol.** They retrieve once and answer; MeMo talks to its memory for up to 16 turns. The paper's own ablation (appendix J.2) runs MeMo in a single pass, and there the memory in weights loses to the retrievers by 18 to 24 points on BrowseComp-Plus (32.6 against 50.7 and 56.1). No arm runs retrieval with the same multi-turn protocol, so the paper cannot say how much of the win is the memory and how much is the conversation.

**With Gemini as executive, several baselines do worse than no retrieval at all.** On NarrativeQA the executive alone, with no documents, scores 26.6; with BM25 passages, 14.3; with MeMo, 53.6. The protocol also lets the executive decide not to use the memory, so part of the gap may be the executive keeping its own knowledge.

Those two readings set up the experiments: the arm the paper leaves out, a memory on a real corpus of my own, what the memory says when the answer is not there, and what happens when a fact changes.

## The arm that was missing

**I ran the protocol with a plain keyword index as the memory, and it beat every other arm I ran.** Same executive as the paper (Gemini-3-Flash), same two public benchmarks: MuSiQue, multi-hop questions over Wikipedia paragraphs, and NarrativeQA, questions about whole books. Three runs of 300 and 293 questions, judged by Gemini-3.1-Flash-Lite, a smaller model of the same family, against the reference answers.

<figure class="mm-fig">
<svg viewBox="0 0 600 338" role="img" aria-label="On MuSiQue and NarrativeQA the multi-turn protocol over plain BM25 passages (E) scores highest; the protocol with an empty or untrained memory (C, D) scores about as closed book (A)." style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif">
<rect width="600" height="338" fill="#1a1a24" rx="8"/>
<text x="20" y="24" fill="#94a3b8" font-size="12" text-anchor="start" font-weight="normal">Accuracy (%), mean of 3 runs</text>
<text x="20" y="59" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">A closed book</text>
<rect x="230" y="44" width="168.0" height="13" fill="#64748b" rx="2"/>
<text x="403.97" y="55" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">50.9</text>
<rect x="230" y="61" width="149.2" height="13" fill="#94a3b8" rx="2"/>
<text x="385.16" y="72" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">45.2</text>
<text x="20" y="103" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">B BM25, one pass</text>
<rect x="230" y="88" width="205.3" height="13" fill="#64748b" rx="2"/>
<text x="441.26" y="99" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">62.2</text>
<rect x="230" y="105" width="212.2" height="13" fill="#94a3b8" rx="2"/>
<text x="448.19" y="116" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">64.3</text>
<text x="20" y="147" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">C protocol, empty memory</text>
<rect x="230" y="132" width="160.4" height="13" fill="#64748b" rx="2"/>
<text x="396.38" y="143" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">48.6</text>
<rect x="230" y="149" width="158.1" height="13" fill="#94a3b8" rx="2"/>
<text x="394.07" y="160" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">47.9</text>
<text x="20" y="191" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">D protocol, untrained 1.5B</text>
<rect x="230" y="176" width="156.4" height="13" fill="#64748b" rx="2"/>
<text x="392.41999999999996" y="187" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">47.4</text>
<rect x="230" y="193" width="157.4" height="13" fill="#94a3b8" rx="2"/>
<text x="393.41" y="204" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">47.7</text>
<text x="20" y="235" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">F protocol, BM25 read by the 1.5B</text>
<rect x="230" y="220" width="210.9" height="13" fill="#64748b" rx="2"/>
<text x="446.87" y="231" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">63.9</text>
<rect x="230" y="237" width="169.9" height="13" fill="#94a3b8" rx="2"/>
<text x="405.95" y="248" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">51.5</text>
<text x="20" y="279" fill="#5eead4" font-size="12" text-anchor="start" font-weight="bold">E protocol, BM25 passages</text>
<rect x="230" y="264" width="229.0" height="13" fill="#2dd4bf" rx="2"/>
<text x="465.02000000000004" y="275" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">69.4</text>
<rect x="230" y="281" width="228.7" height="13" fill="#5eead4" rx="2"/>
<text x="464.69" y="292" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">69.3</text>
<rect x="230" y="312" width="12" height="10" fill="#64748b"/><text x="248" y="321" fill="#94a3b8" font-size="11" text-anchor="start" font-weight="normal">MuSiQue</text>
<rect x="330" y="312" width="12" height="10" fill="#94a3b8"/><text x="348" y="321" fill="#94a3b8" font-size="11" text-anchor="start" font-weight="normal">NarrativeQA</text>
</svg>
<figcaption>The protocol over plain BM25 passages (E) is the best arm on both benchmarks. With an empty memory that always says "I don't know" (C), or an untrained 1.5B model (D), the protocol scores about what the executive knows alone (A).</figcaption>
</figure>

Three things in that chart:

- **The protocol over BM25 (E) wins:** 69.4 on MuSiQue and 69.3 on NarrativeQA. On NarrativeQA it beats a single pass over the same 500-word passages (49.6) by 20 points. Several targeted queries, each chosen after reading the last reply, are worth that much before any training.
- **The protocol alone adds nothing.** With a memory that always answers "I don't know", or with Qwen2.5-1.5B untrained, the score stays at the executive's own knowledge (A, about 45 to 51). The protocol is a way of asking; it needs something that knows.
- **Putting a small model between the passages and the executive costs accuracy.** When the untrained 1.5B reads the same three passages and answers in one line (F), it loses 5.5 points on MuSiQue and 17.8 on NarrativeQA, where the answer often has to be assembled from a narrative. It does save tokens, 40 to 80 % of the executive's.

One caveat on this part. My closed-book and single-pass scores came out well above the paper's (50.9 against 41.8 on MuSiQue closed book; 62.2 against 23.2 with BM25), so my harness is not the paper's, and I do not compare these numbers with the published MeMo ones. They are a comparison inside one harness, which is what the missing arm needs.

## A memory of my own blog

**On my blog, every arm that reads the text answers above 90 %; the best trained memory, 23 %.** The corpus is the 102 English articles of this site, 265,000 words. I wrote 80 questions with a quote from the article that answers each one: 30 about one article, 20 that need several, 15 about a fact that a later article corrected, and 15 whose answer is not in the blog at all.

The memories follow the paper's recipe at a scale a free GPU can hold. Claude (Sonnet 5.5) generated 15,320 question-answer pairs in the paper's five steps, a fifth of them crossing two articles, and I fine-tuned Qwen2.5 on them for three epochs on Kaggle's free T4s: a 0.5B model (J), a 1.5B model (L), and the 1.5B with a LoRA adapter (K). Training L took 5 h 40 min. The paper's memories are 14B and its pair sets are around 50 times denser per word, so mine is the small end of the idea, the size an agent's memory of one project would have.

The arms that read the text: the whole blog in the executive's context (G, which costs 518,000 prompt tokens a question), an agent with grep that reads line ranges (H, what my own blog-writing agent does today), and the protocol over BM25 (I).

<figure class="mm-fig">
<svg viewBox="0 0 600 392" role="img" aria-label="Every arm that reads the text answers above 88 percent. The trained memories answer at most 28 percent of the questions that have an answer and almost never say they do not know; the untrained 1.5B model abstains instead." style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif">
<rect width="600" height="392" fill="#1a1a24" rx="8"/>
<text x="20" y="24" fill="#94a3b8" font-size="12" text-anchor="start" font-weight="normal">Accuracy (%) on my blog: questions with an answer vs without one</text>
<text x="20" y="57" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">G whole blog in context</text>
<rect x="210" y="43" width="336.6" height="12" fill="#2dd4bf" rx="2"/>
<text x="552.6" y="53" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">99.0</text>
<rect x="210" y="58" width="332.5" height="12" fill="#f59e0b" rx="2"/>
<text x="548.52" y="68" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">97.8</text>
<text x="20" y="97" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">I protocol + BM25</text>
<rect x="210" y="83" width="317.2" height="12" fill="#2dd4bf" rx="2"/>
<text x="533.22" y="93" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">93.3</text>
<rect x="210" y="98" width="332.5" height="12" fill="#f59e0b" rx="2"/>
<text x="548.52" y="108" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">97.8</text>
<text x="20" y="137" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">H grep agent</text>
<rect x="210" y="123" width="315.5" height="12" fill="#2dd4bf" rx="2"/>
<text x="531.52" y="133" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">92.8</text>
<rect x="210" y="138" width="294.8" height="12" fill="#f59e0b" rx="2"/>
<text x="510.78" y="148" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">86.7</text>
<text x="20" y="177" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="normal">L memory 1.5B, trained</text>
<rect x="210" y="163" width="96.6" height="12" fill="#2dd4bf" rx="2"/>
<text x="312.56" y="173" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">28.4</text>
<rect x="210" y="178" width="7.5" height="12" fill="#f59e0b" rx="2"/>
<text x="223.48" y="188" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">2.2</text>
<text x="20" y="217" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="normal">J memory 0.5B, trained</text>
<rect x="210" y="203" width="55.8" height="12" fill="#2dd4bf" rx="2"/>
<text x="271.76" y="213" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">16.4</text>
<rect x="210" y="218" width="30.3" height="12" fill="#f59e0b" rx="2"/>
<text x="246.26" y="228" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">8.9</text>
<text x="20" y="257" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="normal">K memory 1.5B, LoRA</text>
<rect x="210" y="243" width="26.2" height="12" fill="#2dd4bf" rx="2"/>
<text x="242.18" y="253" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">7.7</text>
<rect x="210" y="258" width="22.8" height="12" fill="#f59e0b" rx="2"/>
<text x="238.78" y="268" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">6.7</text>
<text x="20" y="297" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="normal">L0 same 1.5B, untrained</text>
<rect x="210" y="283" width="5.1" height="12" fill="#2dd4bf" rx="2"/>
<text x="221.1" y="293" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">1.5</text>
<rect x="210" y="298" width="317.2" height="12" fill="#f59e0b" rx="2"/>
<text x="533.22" y="308" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">93.3</text>
<text x="20" y="337" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="normal">J0 same 0.5B, untrained</text>
<rect x="210" y="323" width="8.8" height="12" fill="#2dd4bf" rx="2"/>
<text x="224.84" y="333" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">2.6</text>
<rect x="210" y="338" width="22.8" height="12" fill="#f59e0b" rx="2"/>
<text x="238.78" y="348" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">6.7</text>
<rect x="210" y="366" width="12" height="10" fill="#2dd4bf"/><text x="228" y="375" fill="#94a3b8" font-size="11" text-anchor="start" font-weight="normal">answer in the blog (65 questions)</text>
<rect x="440" y="366" width="12" height="10" fill="#f59e0b"/><text x="458" y="375" fill="#94a3b8" font-size="11" text-anchor="start" font-weight="normal">no answer (15)</text>
</svg>
<figcaption>The arms that read the text answer almost everything. The trained memories answer at most 28 % of the questions that have an answer, and they almost never say they don't know. Untrained, the same 1.5B model abstains on 93 % of the questions without an answer and gets almost none of the others.</figcaption>
</figure>

**The memory learns the shape of the answer, not the value.** I checked whether the facts were in the training set at all. For 51 of the 65 answerable questions, some training pair carries the exact answer, and on those L is right 33 % of the time: even when it was trained on the fact, it recalls it one time in three. A typical miss: one article reports that a bug with the push-notification key cost 53 days. L was trained on the pair "How many days of broken push notifications did the VAPID key newline bug cost? → 53 days". Asked in the three runs, it answered 43, 49 and 19 days. The number of days is the shape it kept; the value is what it lost.

The training loss says the same from the other side: L's loss drops in steps at each epoch, 2.0, 1.0, 0.4, the curve of a model memorising its pairs. It memorised them well enough to reproduce their form and not well enough to reproduce their content when the question arrives in other words.

## When the answer is not there

**The trained memories invent an answer to almost every question about something the blog never says, and the executive takes it.** On the 15 questions without an answer, the trained memories said "not in the corpus" to 0 to 0.7 % of the executive's sub-questions. In 41 to 44 of the 45 cells per memory, the final answer was built from what the memory invented, and none of them hedged. The protocol has a filter that discards replies expressing doubt; with these memories it had nothing to filter.

The untrained models show where that comes from. Qwen 1.5B before training says it does not know to 99 % of the sub-questions about my blog, so the executive keeps asking and finally abstains: 93 % right on the questions without an answer, 1.5 % on the rest. Training moves both numbers at once. In cells, it adds 52 right answers on the answerable questions (from 3 of 195 to 55 of 194; one cell was lost to a network error) and loses 41 correct abstentions (42 to 1 of 45). Trained only on questions that have answers, the memory learns that every question has one.

## When a fact stops being true

**Rebuilding the index updates the fact; none of the ways of updating the memory does it reliably.** For this part I changed facts in the blog: 50 controlled edits to a number, a model name or a conclusion in the article that states it, which gives a second version of the corpus. I analysed the 23 edits whose old value the 1.5B memory recalled before the update, so that "gives the old value" means the update failed and not that the memory never knew. Then five ways of moving from the old version to the new one:

| Arm | How it moves to the new version |
|---|---|
| M | BM25 index rebuilt on the new text |
| N | Index that adds the new text and keeps the old (an archive) |
| O | Memory retrained from scratch on the new text |
| P | Old memory fine-tuned on the pairs of the edited articles |
| Q | Old memory merged with a memory of the edited articles (TIES, the paper's method) |

Each answer was coded as the new value, the old one, both, "I don't know" or another value, by a judge that saw the two values as A and B in a random order and did not know which was new. I checked 24 of its codes by hand; all 24 were right.

<figure class="mm-fig">
<svg viewBox="0 0 600 274" role="img" aria-label="After the update, the index rebuilt on the new text gives the new value 93 percent of the time and keeps its controls; every memory in weights gives it 19 to 56 percent of the time, keeps the old value in up to 44 percent, and loses accuracy on facts no edit touched." style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif">
<rect width="600" height="274" fill="#1a1a24" rx="8"/>
<text x="20" y="24" fill="#94a3b8" font-size="12" text-anchor="start" font-weight="normal">Direct question on an edited fact (% of answers)</text>
<text x="560" y="24" fill="#94a3b8" font-size="11" text-anchor="end" font-weight="normal">controls</text>
<text x="20" y="61" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">M index rebuilt on v2</text>
<rect x="190.0" y="46" width="278.4" height="20" fill="#2dd4bf"/>
<text x="329.2" y="60" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">93</text>
<rect x="468.4" y="46" width="12.9" height="20" fill="#f59e0b"/>
<rect x="481.3" y="46" width="8.7" height="20" fill="#64748b"/>
<text x="560" y="61" fill="#e2e8f0" font-size="12" text-anchor="end" font-weight="normal">97%</text>
<text x="20" y="101" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">N index of v1 + v2</text>
<rect x="190.0" y="86" width="130.5" height="20" fill="#2dd4bf"/>
<text x="255.25" y="100" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">44</text>
<rect x="320.5" y="86" width="52.2" height="20" fill="#f59e0b"/>
<text x="346.6" y="100" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">17</text>
<rect x="372.7" y="86" width="73.8" height="20" fill="#e2e8f0"/>
<text x="409.59999999999997" y="100" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">25</text>
<rect x="446.5" y="86" width="34.8" height="20" fill="#94a3b8"/>
<text x="463.9" y="100" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">12</text>
<rect x="481.3" y="86" width="8.7" height="20" fill="#64748b"/>
<text x="560" y="101" fill="#e2e8f0" font-size="12" text-anchor="end" font-weight="normal">97%</text>
<text x="20" y="141" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">O memory retrained on v2</text>
<rect x="190.0" y="126" width="126.0" height="20" fill="#2dd4bf"/>
<text x="253.0" y="140" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">42</text>
<rect x="316.0" y="126" width="52.2" height="20" fill="#f59e0b"/>
<text x="342.1" y="140" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">17</text>
<rect x="368.2" y="126" width="17.4" height="20" fill="#94a3b8"/>
<rect x="385.6" y="126" width="104.4" height="20" fill="#64748b"/>
<text x="437.79999999999995" y="140" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">35</text>
<text x="560" y="141" fill="#e2e8f0" font-size="12" text-anchor="end" font-weight="normal">42%</text>
<text x="20" y="181" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">P memory + edited pairs</text>
<rect x="190.0" y="166" width="169.5" height="20" fill="#2dd4bf"/>
<text x="274.75" y="180" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">56</text>
<rect x="359.5" y="166" width="60.9" height="20" fill="#f59e0b"/>
<text x="389.95" y="180" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">20</text>
<rect x="420.4" y="166" width="4.2" height="20" fill="#e2e8f0"/>
<rect x="424.6" y="166" width="65.1" height="20" fill="#64748b"/>
<text x="457.15" y="180" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">22</text>
<text x="560" y="181" fill="#e2e8f0" font-size="12" text-anchor="end" font-weight="normal">29%</text>
<text x="20" y="221" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">Q memory merged (TIES)</text>
<rect x="190.0" y="206" width="56.4" height="20" fill="#2dd4bf"/>
<text x="218.2" y="220" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">19</text>
<rect x="246.4" y="206" width="130.5" height="20" fill="#f59e0b"/>
<text x="311.65" y="220" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">44</text>
<rect x="376.9" y="206" width="12.9" height="20" fill="#94a3b8"/>
<rect x="389.8" y="206" width="99.9" height="20" fill="#64748b"/>
<text x="439.74999999999994" y="220" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">33</text>
<text x="560" y="221" fill="#e2e8f0" font-size="12" text-anchor="end" font-weight="normal">29%</text>
<rect x="190" y="250" width="11" height="10" fill="#2dd4bf"/><text x="205" y="259" fill="#94a3b8" font-size="10.5" text-anchor="start" font-weight="normal">new value</text>
<rect x="271" y="250" width="11" height="10" fill="#f59e0b"/><text x="286" y="259" fill="#94a3b8" font-size="10.5" text-anchor="start" font-weight="normal">old value</text>
<rect x="352" y="250" width="11" height="10" fill="#e2e8f0"/><text x="367" y="259" fill="#94a3b8" font-size="10.5" text-anchor="start" font-weight="normal">both</text>
<rect x="403" y="250" width="11" height="10" fill="#94a3b8"/><text x="418" y="259" fill="#94a3b8" font-size="10.5" text-anchor="start" font-weight="normal">don't know</text>
<rect x="490" y="250" width="11" height="10" fill="#64748b"/><text x="505" y="259" fill="#94a3b8" font-size="10.5" text-anchor="start" font-weight="normal">other value</text>
</svg>
<figcaption>Asked for an edited fact, the rebuilt index gives the new value 93 % of the time. The memories give it 19 to 56 % of the time and keep the old one in up to 44 %. On the right, accuracy on facts that no edit touched: the index keeps it; every memory update loses some.</figcaption>
</figure>

- **The archive (N) mixes.** With both versions in the index, a quarter of the answers give both values. That is the honest failure: the executive sees the contradiction and reports it.
- **Retraining from scratch (O) still gives the old value 17 % of the time**, and a third of its answers are some other value. It never saw the old version, so these are not memories of it: most of the old-coded replies are a bare "No" to a yes-or-no question whose old answer happened to be no.
- **Fine-tuning on the edited articles (P) is the best memory update**: 56 % new, 20 % old. It also loses 8 points on the facts that nothing touched (29 against the old memory's 37 on the same 24 control questions).
- **The merge (Q) mostly keeps the old value**: 44 % old, 19 % new. It is the method the paper uses to add documents, and here it is the one that updates least.

The 23 edits are the ones the memory knew before the update, which makes the test strict. Over all 50 edits the order is the same: the rebuilt index gives the new value 93 % of the time, the best memory update 49 %.

[TODO-R: why the merge keeps the old value — arm R (merge with the two task vectors equalised in norm) and the weight-space measures, pending.]

Before running it I had predicted that the merge would break the untouched facts more than fine-tuning, as the paper's own merge loses 11 to 19 points. It did not: P and Q both lose 8 points against the old memory, and end on the same 21 of 72. I had also predicted that the update would reach the direct question more often than a question that asks for the fact through another article. On the 7 edits that have both, it does (P 16 against 14 of 21, Q 7 against 3), but with 7 edits that is a direction, not a result.

## What I take from it

**On a corpus the size of one project, a memory in weights is the wrong tool, and the protocol is the part worth keeping.** The multi-turn conversation in which the executive decides what to ask next is what lifted plain BM25 from 50 to 69 on NarrativeQA. The trained memory added nothing a search index does not do better, and it took away the one thing an agent's memory needs most: saying when it does not know.

Three things the experiment does not show. My memories are 1.5B, not 14B; the paper's best results come from the larger ones and from far denser pair sets, so a bigger memory may recall more. My questions all have one shape, a concrete fact inside an experiment the question identifies, which favours any arm that can search for the words in the question. And Claude wrote both the questions and the training pairs, so the memory had every chance to have seen something close to the exam, which only makes its 23 % harder to excuse.

[TODO-REPLICA: replica on a work corpus with human-answered questions, pending.]

Where the documents fit in an index, they belong there, with a protocol that lets the model keep asking. A memory in weights would have to recall, abstain and update before it could replace that, and here it did none of the three.

---

*Code, questions, prompts and per-cell results: [experiments/memory-as-a-model](https://github.com/JaviMaligno/personal-website/tree/main/experiments/memory-as-a-model). The design, with the predictions fixed before the first call, is `DESIGN.md`; everything that was run, including what went wrong, is in `NOTES.md`.*
