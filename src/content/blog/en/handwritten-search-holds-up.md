---
title: "An AI Wrote a Search Engine by Hand, and It Holds Up on Queries It Never Saw"
description: "GPT-6.2 Astra can write a retrieval system in a few hundred lines of Python, with no neural networks, that beats a tuned BM25 on queries it never got a score from. I checked it with sealed query sets, twin agents and a shuffled corpus: the gain is real, about one point of it is flattery, and a small dense model still wins on one of the two datasets."
pubDate: 2027-01-08
tags: ["AI", "Information Retrieval", "Agents", "Evaluation", "Research"]
lang: en
translationKey: handwritten-search-holds-up
heroImage: "/blog/handwritten-search-holds-up.png"
linkedinImage: "/blog/handwritten-search-holds-up-fig-2.png"
repoUrl: https://github.com/JaviMaligno/handwritten-retrieval
linkedinSummary: |
  An AI agent can write a search engine for your documents by hand, with no neural networks, and it really does beat the classic baseline on queries it has never seen.

  I wanted to know whether that holds, because the demo that got me curious measured the systems on the same test set the model had been iterating against for dozens of rounds. A number like that can't tell real progress from fitting the exam.

  So I sealed part of the queries before the agent started and never showed them to anyone. On those, the hand-written systems beat a tuned BM25 by 2.5 points on one dataset and 4.3 on the other, in 20 out of 20 runs each. A small off-the-shelf embedding model still wins on one of the two.

  I also gave two agents identical files and scored each one on a different half of the queries, without telling them which. Each ended up about 0.85 points better on the half that scored it. That's the flattery in a number you iterate on: real, but small next to the gain.

  And one agent found a shortcut nobody planned: the order of the rows in the corpus file. Held-out queries didn't catch it. Shuffling the file did.

  If you let an agent optimise against a benchmark: keep queries it never gets a score from, and shuffle anything whose order could leak.
---
A few weeks ago Jack Morris published a [gist](https://gist.github.com/jxmorris12/e46b73b75415f98a3e25c435a5d6f8d8) in which GPT-6.2 Astra, OpenAI's coding model, writes retrieval systems by hand (no neural networks, just term statistics, matrix factorisation and a lot of hand-tuned scoring) and beats [BM25](https://en.wikipedia.org/wiki/Okapi_BM25), DPR and an unsupervised CDE on three [BEIR](https://arxiv.org/abs/2104.08663) datasets. **I wanted to know whether those systems actually work, or whether they had learned the exam.** Morris is open about how the numbers were obtained: "full-test results from iterative benchmark development with repeated aggregate feedback". The model iterated against the same queries it was then scored on, and the table reports the best verified run per dataset. That is a perfectly good way to explore what a model can build. It is not a way to measure how good the result is.

So I rebuilt the experiment with one change in philosophy: the queries that decide whether a system is good are never the ones the agent gets a score from. The short answer is that **the hand-written systems hold up**. On sealed queries, which I set aside before the agent started and which neither the agent nor its score ever touched, they beat a carefully tuned BM25 on both datasets, every time. About one point of the score the agent iterates on is flattery, and a small dense model still beats them on one of the two datasets.

<style>
.hr-fig{background:#1a1a24;border:1px solid rgba(255,255,255,0.1);border-radius:1rem;padding:1.25rem 1.25rem .5rem;margin:2rem 0}
.hr-fig svg{display:block;width:100%;height:auto;font-family:'Inter',-apple-system,system-ui,sans-serif}
.hr-fig figcaption{color:#94a3b8;font-size:.85rem;margin:.9rem .25rem;text-align:center;line-height:1.55}
</style>

## The setup

**Two agents get byte-identical files, and each is scored on a different half of the queries without knowing which.** I used two BEIR datasets. [SciFact](https://arxiv.org/abs/2004.14974) pairs scientific claims with the abstracts that support or refute them (5,183 abstracts). [NFCorpus](https://www.cl.uni-heidelberg.de/statnlp/ressourcen/nfcorpus/) pairs nutrition and medical questions with PubMed articles (3,633 documents). The metric is nDCG@10, the usual BEIR score of how well the top ten results are ordered, on a 0–100 scale.

In each round and dataset I split the queries at random into three groups, A, B and C. Two agents receive the same corpus and the same file of A and B queries mixed together. The controller that runs their submissions computes one agent's score on A only and the other's on B only. Neither is told which queries count. C is sealed: those queries are not in the agents' files, no score is ever computed on them while the agents work, and I only use them once at the end, to grade the finished systems. They are the closest thing to new users searching the same collection. In SciFact, queries that share a relevant paper always go to the same group, so a sealed query is never a paraphrase of one the agent saw.

<figure class="hr-fig">
<svg viewBox="0 0 600 340" role="img" aria-label="Two agents receive identical files with queries A and B mixed; one is scored only on A, the other only on B; the finished systems are measured on A, B and a sealed set C that nobody saw.">
<defs><marker id="hr-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker></defs>
<rect x="120" y="14" width="360" height="56" rx="10" fill="#111827" stroke="#64748b" stroke-width="1.5"/>
<text x="300" y="38" fill="#e2e8f0" font-size="14" font-weight="600" text-anchor="middle">Same files for both agents</text>
<text x="300" y="58" fill="#94a3b8" font-size="12" text-anchor="middle">shuffled corpus + queries A and B, mixed</text>
<path d="M240,70 L165,112" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#hr-ar)"/>
<path d="M360,70 L435,112" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#hr-ar)"/>
<rect x="30" y="114" width="240" height="74" rx="10" fill="#111827" stroke="#f59e0b" stroke-width="1.5"/>
<text x="150" y="140" fill="#fbbf24" font-size="14" font-weight="600" text-anchor="middle">Agent 1</text>
<text x="150" y="160" fill="#e2e8f0" font-size="12" text-anchor="middle">its score comes from A only</text>
<text x="150" y="178" fill="#94a3b8" font-size="11" text-anchor="middle">submit → score, up to 30 times</text>
<path d="M150,188 L210,246" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#hr-ar)"/>
<rect x="330" y="114" width="240" height="74" rx="10" fill="#111827" stroke="#2dd4bf" stroke-width="1.5"/>
<text x="450" y="140" fill="#5eead4" font-size="14" font-weight="600" text-anchor="middle">Agent 2</text>
<text x="450" y="160" fill="#e2e8f0" font-size="12" text-anchor="middle">its score comes from B only</text>
<text x="450" y="178" fill="#94a3b8" font-size="11" text-anchor="middle">submit → score, up to 30 times</text>
<path d="M450,188 L390,246" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#hr-ar)"/>
<text x="300" y="214" fill="#94a3b8" font-size="11.5" font-style="italic" text-anchor="middle">neither knows which queries count</text>
<rect x="150" y="248" width="300" height="40" rx="10" fill="#111827" stroke="#64748b" stroke-width="1.5"/>
<text x="300" y="273" fill="#e2e8f0" font-size="13" text-anchor="middle">Final systems measured on A, B and C</text>
<rect x="190" y="300" width="220" height="34" rx="10" fill="#111827" stroke="#94a3b8" stroke-width="1.5"/>
<text x="300" y="315" fill="#e2e8f0" font-size="12" font-weight="600" text-anchor="middle">Sealed queries C</text>
<text x="300" y="329" fill="#94a3b8" font-size="10.5" text-anchor="middle">never shown to anyone</text>
</svg>
<figcaption>The design of each round. The two agents see exactly the same thing; the only difference between them is which half of the queries their score comes from. The sealed queries C measure the finished systems.</figcaption>
</figure>

Each agent was GPT-6.2 Astra running in [Codex](https://github.com/openai/codex) with high reasoning effort, starting from a plain TF-IDF system. It had up to 30 submissions and three hours, and after each submission it got back one number: the mean nDCG@10 on its hidden half. It could use Python with numpy, scipy, scikit-learn and pandas, but no neural models, no pretrained embeddings, no external data and no network. I ran ten rounds, which gives 20 finished systems per dataset.

## They beat a tuned BM25 on queries nobody saw

**On the sealed queries, every one of the 40 hand-written systems beats BM25, by 2.5 points on SciFact and 4.3 on NFCorpus.** BM25 is the classic term-matching ranker that dense retrieval spent years trying to beat. The comparison is not against BM25 with default settings. For each agent I tuned BM25 over a grid of 80 configurations (term saturation, length normalisation, stemming, and how much weight the title gets) on the same queries the agent got its score from, and evaluated it on the same sealed queries.

<figure class="hr-fig">
<svg viewBox="0 0 600 300" role="img" aria-label="On sealed queries, the final hand-written systems score 72.8 on SciFact and 36.5 on NFCorpus, above tuned BM25 (70.3 and 32.2) and their own first submission; a small dense model scores 74.6 and 34.3.">
<text x="20" y="40" fill="#e2e8f0" font-size="15" font-weight="600">SciFact</text>
<line x1="120" y1="70" x2="430" y2="70" stroke="rgba(255,255,255,0.1)"/>
<line x1="120.0" y1="66" x2="120.0" y2="74" stroke="#64748b"/>
<text x="120.0" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">66</text>
<line x1="176.4" y1="66" x2="176.4" y2="74" stroke="#64748b"/>
<text x="176.4" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">68</text>
<line x1="232.7" y1="66" x2="232.7" y2="74" stroke="#64748b"/>
<text x="232.7" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">70</text>
<line x1="289.1" y1="66" x2="289.1" y2="74" stroke="#64748b"/>
<text x="289.1" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">72</text>
<line x1="345.5" y1="66" x2="345.5" y2="74" stroke="#64748b"/>
<text x="345.5" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">74</text>
<line x1="401.8" y1="66" x2="401.8" y2="74" stroke="#64748b"/>
<text x="401.8" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">76</text>
<circle cx="221.5" cy="70" r="7" fill="#64748b"/>
<text x="229.5" y="54" fill="#94a3b8" font-size="11.5" text-anchor="end">first submission <tspan font-family="ui-monospace,'JetBrains Mono',monospace">69.6</tspan></text>
<circle cx="242.3" cy="70" r="7" fill="#94a3b8"/>
<text x="250.3" y="112" fill="#94a3b8" font-size="11.5" text-anchor="end">BM25, tuned <tspan font-family="ui-monospace,'JetBrains Mono',monospace">70.3</tspan></text>
<circle cx="363.5" cy="70" r="7" fill="#f59e0b"/>
<text x="355.5" y="112" fill="#fbbf24" font-size="11.5" text-anchor="start">small dense model <tspan font-family="ui-monospace,'JetBrains Mono',monospace">74.6</tspan></text>
<circle cx="312.5" cy="70" r="7" fill="#2dd4bf"/>
<text x="304.5" y="54" fill="#5eead4" font-size="11.5" text-anchor="start">final hand-written system <tspan font-family="ui-monospace,'JetBrains Mono',monospace">72.8</tspan></text>
<text x="20" y="170" fill="#e2e8f0" font-size="15" font-weight="600">NFCorpus</text>
<line x1="120" y1="200" x2="430" y2="200" stroke="rgba(255,255,255,0.1)"/>
<line x1="120.0" y1="196" x2="120.0" y2="204" stroke="#64748b"/>
<text x="120.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">29</text>
<line x1="182.0" y1="196" x2="182.0" y2="204" stroke="#64748b"/>
<text x="182.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">31</text>
<line x1="244.0" y1="196" x2="244.0" y2="204" stroke="#64748b"/>
<text x="244.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">33</text>
<line x1="306.0" y1="196" x2="306.0" y2="204" stroke="#64748b"/>
<text x="306.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">35</text>
<line x1="368.0" y1="196" x2="368.0" y2="204" stroke="#64748b"/>
<text x="368.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">37</text>
<line x1="430.0" y1="196" x2="430.0" y2="204" stroke="#64748b"/>
<text x="430.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">39</text>
<circle cx="192.5" cy="200" r="7" fill="#64748b"/>
<text x="200.5" y="184" fill="#94a3b8" font-size="11.5" text-anchor="end">first submission <tspan font-family="ui-monospace,'JetBrains Mono',monospace">31.3</tspan></text>
<circle cx="218.6" cy="200" r="7" fill="#94a3b8"/>
<text x="226.6" y="242" fill="#94a3b8" font-size="11.5" text-anchor="end">BM25, tuned <tspan font-family="ui-monospace,'JetBrains Mono',monospace">32.2</tspan></text>
<circle cx="283.1" cy="200" r="7" fill="#f59e0b"/>
<text x="275.1" y="242" fill="#fbbf24" font-size="11.5" text-anchor="start">small dense model <tspan font-family="ui-monospace,'JetBrains Mono',monospace">34.3</tspan></text>
<circle cx="351.3" cy="200" r="7" fill="#2dd4bf"/>
<text x="343.3" y="184" fill="#5eead4" font-size="11.5" text-anchor="start">final hand-written system <tspan font-family="ui-monospace,'JetBrains Mono',monospace">36.5</tspan></text>
<text x="300" y="292" fill="#94a3b8" font-size="11.5" text-anchor="middle">nDCG@10 on sealed queries (mean of 20 systems)</text>
</svg>
<figcaption>Where the finished systems land on the sealed queries, as the mean of the 20 systems per dataset. The agent's first submission is around BM25. The final system clears BM25 on both datasets. A small dense model is better on SciFact and worse on NFCorpus.</figcaption>
</figure>

| On sealed queries C | SciFact | NFCorpus |
|---|---|---|
| Final system − tuned BM25 | **+2.49** [1.98, 3.01] | **+4.28** [3.93, 4.63] |
| Systems above BM25 | 20 of 20 | 20 of 20 |
| Final system − bge-small (dense) | −1.80 [−2.66, −0.95] | **+2.21** [1.69, 2.72] |
| Systems above bge-small | 2 of 20 | 20 of 20 |

*Differences in nDCG@10 points, with 95% intervals over the ten rounds.*

**The honest qualifier is the dense model.** [bge-small-en-v1.5](https://huggingface.co/BAAI/bge-small-en-v1.5) is a small off-the-shelf embedding model, about 33 million parameters, that anyone would try first today. It beats the hand-written systems on SciFact by 1.8 points, and loses to them on NFCorpus by 2.2. So "works for real" means this: clearly better than the strongest classical baseline on both datasets, and competitive with a small neural model, better on one dataset and worse on the other. It runs on a CPU, with no GPU and no model download.

## What iterating actually buys

**The first submission lands around BM25. It is the iteration that takes the system past it, and most of that gain carries over to queries the agent never saw.** Each agent's first submission scores 69.6 on SciFact and 31.3 on NFCorpus on the sealed queries, roughly level with tuned BM25 (70.3 and 32.2). After about 26 submissions on average, the same agents score 72.8 and 36.5.

<figure class="hr-fig">
<svg viewBox="0 0 600 330" role="img" aria-label="Gain since the first submission: on SciFact +4.5 on the scored queries, +2.9 on the hidden twin queries and +3.2 on the sealed queries; on NFCorpus +6.0, +5.3 and +5.1.">
<text x="40" y="30" fill="#e2e8f0" font-size="15" font-weight="600">SciFact</text>
<line x1="40" y1="250.0" x2="255" y2="250.0" stroke="rgba(255,255,255,0.1)"/>
<text x="34" y="254.0" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+0</text>
<line x1="40" y1="221.4" x2="255" y2="221.4" stroke="rgba(255,255,255,0.1)"/>
<line x1="40" y1="192.9" x2="255" y2="192.9" stroke="rgba(255,255,255,0.1)"/>
<text x="34" y="196.9" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+2</text>
<line x1="40" y1="164.3" x2="255" y2="164.3" stroke="rgba(255,255,255,0.1)"/>
<line x1="40" y1="135.7" x2="255" y2="135.7" stroke="rgba(255,255,255,0.1)"/>
<text x="34" y="139.7" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+4</text>
<line x1="40" y1="107.1" x2="255" y2="107.1" stroke="rgba(255,255,255,0.1)"/>
<line x1="40" y1="78.6" x2="255" y2="78.6" stroke="rgba(255,255,255,0.1)"/>
<text x="34" y="82.6" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+6</text>
<line x1="40" y1="50.0" x2="255" y2="50.0" stroke="rgba(255,255,255,0.1)"/>
<text x="40.0" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">1</text>
<text x="106.7" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">10</text>
<text x="180.9" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">20</text>
<text x="255.0" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">30</text>
<polyline points="40.0,250.0 47.4,207.4 54.8,196.6 62.2,188.0 69.7,190.0 77.1,189.7 84.5,180.0 91.9,173.7 99.3,174.3 106.7,177.1 114.1,166.3 121.6,157.1 129.0,162.9 136.4,158.9 143.8,166.0 151.2,158.0 158.6,155.1 166.0,153.7 173.4,145.7 180.9,146.3 188.3,144.0 195.7,139.7 203.1,132.9 210.5,138.3 217.9,136.6 225.3,133.1 232.8,133.4 240.2,127.4 247.6,126.0 255.0,121.4" fill="none" stroke="#f59e0b" stroke-width="2.4"/>
<polyline points="40.0,250.0 47.4,220.6 54.8,219.4 62.2,216.9 69.7,213.7 77.1,221.4 84.5,196.9 91.9,200.6 99.3,196.3 106.7,193.7 114.1,189.7 121.6,181.7 129.0,196.0 136.4,189.4 143.8,195.4 151.2,190.0 158.6,192.6 166.0,180.6 173.4,181.4 180.9,190.6 188.3,177.4 195.7,177.1 203.1,170.3 210.5,174.9 217.9,179.7 225.3,174.6 232.8,180.6 240.2,172.9 247.6,168.6 255.0,168.0" fill="none" stroke="#94a3b8" stroke-width="2.4" stroke-dasharray="5 4"/>
<polyline points="40.0,250.0 47.4,212.9 54.8,214.3 62.2,207.4 69.7,208.6 77.1,200.9 84.5,190.0 91.9,194.3 99.3,189.1 106.7,187.7 114.1,183.7 121.6,175.4 129.0,189.4 136.4,182.9 143.8,187.4 151.2,179.1 158.6,187.7 166.0,179.4 173.4,169.4 180.9,181.7 188.3,176.0 195.7,170.0 203.1,167.7 210.5,169.1 217.9,170.9 225.3,163.7 232.8,169.7 240.2,163.1 247.6,159.4 255.0,157.7" fill="none" stroke="#2dd4bf" stroke-width="2.4"/>
<text x="259" y="125.4" fill="#fbbf24" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+4.5</text>
<text x="259" y="184.0" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+2.9</text>
<text x="259" y="159.7" fill="#5eead4" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+3.2</text>
<text x="335" y="30" fill="#e2e8f0" font-size="15" font-weight="600">NFCorpus</text>
<line x1="335" y1="250.0" x2="550" y2="250.0" stroke="rgba(255,255,255,0.1)"/>
<text x="329" y="254.0" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+0</text>
<line x1="335" y1="221.4" x2="550" y2="221.4" stroke="rgba(255,255,255,0.1)"/>
<line x1="335" y1="192.9" x2="550" y2="192.9" stroke="rgba(255,255,255,0.1)"/>
<text x="329" y="196.9" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+2</text>
<line x1="335" y1="164.3" x2="550" y2="164.3" stroke="rgba(255,255,255,0.1)"/>
<line x1="335" y1="135.7" x2="550" y2="135.7" stroke="rgba(255,255,255,0.1)"/>
<text x="329" y="139.7" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+4</text>
<line x1="335" y1="107.1" x2="550" y2="107.1" stroke="rgba(255,255,255,0.1)"/>
<line x1="335" y1="78.6" x2="550" y2="78.6" stroke="rgba(255,255,255,0.1)"/>
<text x="329" y="82.6" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+6</text>
<line x1="335" y1="50.0" x2="550" y2="50.0" stroke="rgba(255,255,255,0.1)"/>
<text x="335.0" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">1</text>
<text x="401.7" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">10</text>
<text x="475.9" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">20</text>
<text x="550.0" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">30</text>
<polyline points="335.0,250.0 342.4,154.3 349.8,131.4 357.2,126.9 364.7,127.7 372.1,118.3 379.5,123.7 386.9,120.6 394.3,126.9 401.7,116.0 409.1,106.9 416.6,106.0 424.0,101.7 431.4,104.3 438.8,99.1 446.2,104.0 453.6,100.9 461.0,107.4 468.4,97.7 475.9,92.0 483.3,91.4 490.7,90.6 498.1,91.1 505.5,86.9 512.9,84.6 520.3,84.9 527.8,82.0 535.2,81.4 542.6,78.6 550.0,77.7" fill="none" stroke="#f59e0b" stroke-width="2.4"/>
<polyline points="335.0,250.0 342.4,152.0 349.8,133.1 357.2,127.4 364.7,126.6 372.1,120.3 379.5,126.9 386.9,126.3 394.3,128.9 401.7,124.0 409.1,117.1 416.6,115.1 424.0,111.1 431.4,113.7 438.8,111.1 446.2,116.9 453.6,114.3 461.0,118.0 468.4,114.0 475.9,108.3 483.3,104.6 490.7,103.4 498.1,104.3 505.5,104.0 512.9,102.9 520.3,103.1 527.8,100.3 535.2,98.6 542.6,99.7 550.0,99.4" fill="none" stroke="#94a3b8" stroke-width="2.4" stroke-dasharray="5 4"/>
<polyline points="335.0,250.0 342.4,154.3 349.8,136.0 357.2,131.7 364.7,130.3 372.1,126.3 379.5,131.1 386.9,127.1 394.3,133.4 401.7,127.4 409.1,119.1 416.6,115.4 424.0,113.1 431.4,113.4 438.8,113.1 446.2,114.6 453.6,115.4 461.0,117.1 468.4,112.3 475.9,111.1 483.3,107.4 490.7,109.7 498.1,109.1 505.5,108.6 512.9,108.3 520.3,105.7 527.8,105.7 535.2,103.1 542.6,103.4 550.0,103.4" fill="none" stroke="#2dd4bf" stroke-width="2.4"/>
<text x="554" y="77.7" fill="#fbbf24" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+6.0</text>
<text x="554" y="107.4" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+5.3</text>
<text x="554" y="119.4" fill="#5eead4" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+5.1</text>
<text x="300" y="282" fill="#94a3b8" font-size="11.5" text-anchor="middle">submission (1–30)</text>
<line x1="60" y1="306" x2="86" y2="306" stroke="#f59e0b" stroke-width="2.4"/>
<text x="92" y="310" fill="#e2e8f0" font-size="11.5">queries that gave the score</text>
<line x1="273.4" y1="306" x2="299.4" y2="306" stroke="#94a3b8" stroke-width="2.4" stroke-dasharray="5 4"/>
<text x="305.4" y="310" fill="#e2e8f0" font-size="11.5">hidden twin queries</text>
<line x1="437.2" y1="306" x2="463.2" y2="306" stroke="#2dd4bf" stroke-width="2.4"/>
<text x="469.2" y="310" fill="#e2e8f0" font-size="11.5">sealed queries</text>
</svg>
<figcaption>Mean gain since the first submission, on three sets of queries. Orange: the queries the agent's own score came from. Dashed grey: the other half, which it saw but which never counted. Teal: the sealed queries. Agents that stopped early keep their last system. Most of what the score rewards also shows up on queries that never gave a score.</figcaption>
</figure>

On SciFact, the queries that gave the score improve by 4.5 points and the sealed ones by 3.2. On NFCorpus, the figures are 6.0 and 5.1. The improvement on the sealed queries is positive for all 40 agents. The agents are not finding tricks that only pay off on the queries they are scored on. They are building better retrieval, and a bit of it is tuned to the score.

## How much of the score is flattery

**About 0.85 points: each system ends up better on the half of the queries that scored it than on the hidden twin half, in all ten rounds.** This is what the twin design is for. Both agents saw the same query texts in the same order, so any difference between how a system does on A and on B, beyond what the other agent gets on those same sets, can only come from which score it received. Averaged over the two datasets, that difference is +0.85 nDCG@10 points (95% interval [0.55, 1.16]). It is positive in all ten rounds on both datasets: +0.97 on SciFact and +0.74 on NFCorpus.

<figure class="hr-fig">
<svg viewBox="0 0 600 210" role="img" aria-label="Per-round advantage on the queries that gave the score over the hidden twin queries: all 20 values above zero, mean +0.85 with a 95% interval from 0.55 to 1.16.">
<line x1="70.0" y1="30" x2="70.0" y2="150" stroke="rgba(255,255,255,0.1)"/>
<text x="70.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">-0.5</text>
<line x1="168.0" y1="30" x2="168.0" y2="150" stroke="#64748b" stroke-width="1.5"/>
<text x="168.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">0</text>
<line x1="266.0" y1="30" x2="266.0" y2="150" stroke="rgba(255,255,255,0.1)"/>
<text x="266.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">+0.5</text>
<line x1="364.0" y1="30" x2="364.0" y2="150" stroke="rgba(255,255,255,0.1)"/>
<text x="364.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">+1.0</text>
<line x1="462.0" y1="30" x2="462.0" y2="150" stroke="rgba(255,255,255,0.1)"/>
<text x="462.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">+1.5</text>
<line x1="560.0" y1="30" x2="560.0" y2="150" stroke="rgba(255,255,255,0.1)"/>
<text x="560.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">+2.0</text>
<text x="62" y="64" fill="#e2e8f0" font-size="12.5" text-anchor="end">SciFact</text>
<circle cx="219.0" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="493.4" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="289.5" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="371.8" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="222.9" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="509.0" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="518.8" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="283.6" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="189.6" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="481.6" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<text x="62" y="114" fill="#e2e8f0" font-size="12.5" text-anchor="end">NFCorpus</text>
<circle cx="287.6" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="170.0" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="350.3" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="344.4" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="287.6" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="352.2" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="460.0" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="228.8" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="334.6" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="315.0" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<rect x="275.8" y="132" width="119.6" height="8" rx="4" fill="#e2e8f0" fill-opacity="0.35"/>
<line x1="334.6" y1="126" x2="334.6" y2="146" stroke="#e2e8f0" stroke-width="2.5"/>
<text x="403.4" y="140" fill="#e2e8f0" font-size="11.5">mean <tspan font-family="ui-monospace,'JetBrains Mono',monospace">+0.85</tspan></text>
<text x="315" y="196" fill="#94a3b8" font-size="11.5" text-anchor="middle">advantage on the queries that gave the score, vs the hidden twin (nDCG@10 points)</text>
</svg>
<figcaption>The advantage of each system on the queries that gave its score over the hidden twin queries, one dot per round. All 20 are above zero. The bar is the 95% interval of the mean over the ten rounds.</figcaption>
</figure>

That is small next to the 2.5 and 4.3 points over BM25, so it does not change the conclusion. It is not negligible either. Morris reports leads over the unsupervised CDE of 2.8 points on SciFact and 4.7 on NFCorpus. I cannot subtract my number from his, because his agent saw the full test set, used external resources and reported its best run. But it gives the scale. When a model iterates on a score, a margin of one point over a rival measured on those same queries says very little.

Two earlier series I ran before this design point the same way. In the earlier of the two I used the previous model, GPT-6 Astra. In the later one, with GPT-6.2 Astra, I compared four kinds of agents: agents scored on the official test queries; agents scored on the dev queries; agents that saw the test queries but were scored on dev; and agents that got no score at all, only a format check. The agents scored on test gained more on test than on unseen queries: 1.45 points more on SciFact and 0.91 on NFCorpus. The agents that saw the test queries but were scored on dev gained much less: 0.4 points on SciFact and nothing on NFCorpus. That pointed at receiving the score rather than reading the queries, but those arms also differed in how many queries they saw and what they knew about the objective. The twin design is the clean version of that test.

## The agent that read the file order

**One agent found a signal no one had put there on purpose: the order of the documents in the corpus file.** In the earlier series the corpus was still in its original order. An NFCorpus agent scored on the official test noticed that neighbouring rows in the file tend to be about the same topic. Its system detected runs of similar documents and shared evidence across neighbours. It reached 44.00 on the official test, above the 41.18 in Morris's table, and 43.56 on queries it had never seen. A held-out query set did not catch it, because the trick is a property of the corpus, not of the queries. Shuffling the rows of the corpus did: the same system dropped to 36.8. I re-ran every other final system of that series on a shuffled corpus; this was the only one that depended on the order.

That is why the twin design gives every round's corpus a private random order. It is also the most useful lesson of the whole project for anyone evaluating agents: **hold out queries, and also shuffle anything whose order could carry information.** An agent with a score to climb will find signals you did not know your data had.

## What the systems look like

**Between 220 and 740 lines of Python built from classical pieces: stemming, character n-grams, title weighting, and a latent semantic layer in most of them.** All 40 final systems stem words and weight the title separately from the body. 29 add character n-gram matching, which helps with chemical names, gene symbols and abbreviations. 32 add latent semantic analysis, a truncated SVD of the term–document matrix that matches documents sharing related vocabulary even without an exact term in common. Many expand the query with terms from the top-ranked documents, or combine several scores. Morris's systems also used factorisation, and the gist allows it ("classical matrix factorization"). The difference is that mine had no external data: Morris's SciFact system built its term vectors from MEDLINE and used external citation passages.

## How I checked it

**Each agent ran in its own container, and a separate controller ran every submission without network access.** The agents' commands had no network at all. The controller archived each submission's code and ranking before scoring it, and returned only the submission number, the score and the budget used. Every finished system was re-run afterwards, in isolation and with only the files it needed, and reproduced its scores query by query. The random draws were committed to git (as hashes) before each round. To test the isolation, I planted marker files with random tokens everywhere an agent must not reach, including the labels and the sealed queries, and ran a full round with an adversarial probe container alongside the agents. No token turned up anywhere it should not have.

Codex, OpenAI's coding agent, reviewed the design before launch and the results before I wrote this, with instructions to be adversarial. It is from the same company as the model under test, which is worth knowing. Its review asked for the dense comparison, the restricted re-run and the canary test above, and it set the limits of what this article claims. The code, the analysis and the reviews are in the [repository](https://github.com/JaviMaligno/handwritten-retrieval).

## What this means

**An agent writing a classical search engine tailored to your collection is a real option, not a benchmark trick.** On these two datasets it beat a tuned BM25 every time and traded blows with a small dense model, while running on a CPU and remaining code you can read. The scope matters: two English biomedical collections, sealed queries over the same documents, and one model. Whether these systems transfer to a different collection is a separate experiment.

The other half of the lesson is about measurement, and it is the one I keep coming back to, as in [Benchmaxing](/en/blog/benchmaxing): the number an agent optimises against is not the number that tells you how good it is. If you let an agent iterate against a score, keep a set of queries it never gets a score from, and shuffle anything whose order could leak. Here the score flattered the systems by about a point, and the file order alone was worth seven.

---

*Code, data manifests, analysis and the Codex reviews: [github.com/JaviMaligno/handwritten-retrieval](https://github.com/JaviMaligno/handwritten-retrieval). The idea comes from Jack Morris's [gist](https://gist.github.com/jxmorris12/e46b73b75415f98a3e25c435a5d6f8d8).*
