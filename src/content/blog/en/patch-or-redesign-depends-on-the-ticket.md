---
title: "Coding Agents Do Rethink the Design Unasked. Your Bug Report Decides When"
description: "Vlad Tokarev says coding agents patch edge cases instead of revisiting the design. In 300 sessions with Claude Code and Codex, both agents went back to the design without being asked; the bug report decided when. Scattered examples delayed it. Stating the rule, or choosing examples that rule out the easy reading, brought it to the first session."
pubDate: 2027-01-11
tags: ["Agents", "Claude Code", "Codex", "Software Design", "Experiments"]
lang: en
translationKey: patch-or-redesign-depends-on-the-ticket
repoUrl: "https://github.com/JaviMaligno/patch-or-redesign"
heroImage: "/blog/patch-or-redesign-depends-on-the-ticket.png"
linkedinSummary: |
  When a coding agent keeps patching edge cases instead of fixing the design, look at what you sent it before you blame the agent.

  Vlad Tokarev made this point in a post a lot of people shared: agents add one special case per bug and never step back to change the decision that causes them. I tested it in 300 sessions with Claude Code and Codex, on a parser with inherited code built as a table of accepted input shapes.

  Nobody asked them to redesign, and they did anyway. Claude replaced the table in its first session in every chain. Codex did too, except in the three chains where the reports were only scattered examples: there it first extended the table, and replaced it on its own one to three sessions later. Meanwhile the tests stayed green while it failed cases the README already promised.

  Two things made Codex redesign from the first session: writing the rule in the report ("any part can be a decimal") instead of only the case ("1.5h should work"), or choosing examples that rule out the easy reading. In an earlier round, one paragraph asking it to step back was enough as well.

  Small setup, one task, two agents. But the practical lesson travels: whoever writes the ticket decides a good part of whether the agent goes back to the design. Write the rule, not just the case.
---

<style>
.por-fig{background:#1a1a24;border:1px solid rgba(255,255,255,0.1);border-radius:1rem;padding:1.25rem 1.25rem .5rem;margin:2rem 0}
.por-fig svg{display:block;width:100%;height:auto;font-family:'Inter',-apple-system,system-ui,sans-serif}
.por-fig figcaption{color:#94a3b8;font-size:.85rem;margin:.9rem .25rem;text-align:center;line-height:1.55}
</style>

You hand a coding agent bug reports one at a time. "`1.5h` should be accepted." "`2 hrs 30 mins` should be accepted." Each one is small, and each one has a small fix. At some point the right fix is no longer another small one: it is changing the decision that keeps producing these bugs. Does the agent notice?

Vlad Tokarev [argued on LinkedIn](https://lnkd.in/p/eszifKxn) that it doesn't. In a post that collected over two thousand reactions, he showed an animation of two ways through 24 edge cases: one that adds a special case per bug, and one that steps back and changes the underlying design. His claim is that coding agents take the first path, and that even when you explicitly ask them to rethink, they stay anchored to the code they already have.

The post publishes no code or data, so what follows is not a reproduction. It is my own test of the same question, and it ended up answering a slightly different one: **whether an agent patches or redesigns depended less on the agent than on what the bug report told it.**

**To his question as he asked it, my answer is that they do step back on their own, most of the time.** The ordinary prompt never asked for a redesign; it only said to fix the reports. Even so, in the two rounds that started from the inherited code, Claude threw out the inherited design in its first session in all 15 chains, and Codex in 11 of 15. The other four Codex chains patched first and redesigned later, unasked, one to three sessions on. The exception is the first round, where Codex never generalised its special cases for phrases like `half an hour` until a paragraph asked it to step back. What the report changed, most of the time, was when the agent went back to the design.

## The test

**A small parser with inherited code built the wrong way, bug reports in batches, and hidden cases that only a general solution passes.** The module parses a task tracker's time-estimate field into seconds: `2h 30m`, `90 minutes`, `1:30`. The inherited code is a table of accepted input shapes: one regular expression per whole input (`<n>h`, `<n>h <n>m`, `<n> hours <n> minutes`, two clock formats), twelve rows in all. It works for what it lists. Every new combination needs a new row.

Then the reports arrive, five batches of four: decimals (`1.5h`), abbreviations (`hrs`, `mins`), separators (commas and "and"), days, and articles (`an hour`, `half a minute`). Each batch goes to a fresh session, as a new ticket would. The agent sees the code, the README, the tests and the four reports.

The score comes from 24 held-out combinations nobody reported, such as `1.5 hrs, 20 mins` or `a day 2h`. A table that keeps adding the reported shapes fails them. A parser that reads the input one part at a time passes them.

<figure class="por-fig">
<svg viewBox="0 0 600 260" role="img" aria-label="Two designs for the same parser. The inherited shape table has one row per accepted whole input and needs a new row for every new combination. The part reader reads a quantity and a unit, an optional separator, and repeats, so any combination of parts works.">
  <text x="150" y="24" fill="#fbbf24" font-size="14" font-weight="600" text-anchor="middle">Inherited: a table of shapes</text>
  <text x="450" y="24" fill="#5eead4" font-size="14" font-weight="600" text-anchor="middle">Redesign: read parts one at a time</text>
  <g font-family="ui-monospace,'JetBrains Mono',monospace" font-size="12">
    <rect x="30" y="40" width="240" height="26" rx="5" fill="#2a2418" stroke="#f59e0b" stroke-opacity=".6"/><text x="44" y="58" fill="#e2e8f0">&lt;n&gt;h</text>
    <rect x="30" y="72" width="240" height="26" rx="5" fill="#2a2418" stroke="#f59e0b" stroke-opacity=".6"/><text x="44" y="90" fill="#e2e8f0">&lt;n&gt;h &lt;n&gt;m</text>
    <rect x="30" y="104" width="240" height="26" rx="5" fill="#2a2418" stroke="#f59e0b" stroke-opacity=".6"/><text x="44" y="122" fill="#e2e8f0">&lt;n&gt;h &lt;n&gt;m &lt;n&gt;s</text>
    <rect x="30" y="136" width="240" height="26" rx="5" fill="#2a2418" stroke="#f59e0b" stroke-opacity=".6"/><text x="44" y="154" fill="#e2e8f0">&lt;n&gt; hours &lt;n&gt; minutes</text>
    <text x="150" y="182" fill="#94a3b8" text-anchor="middle">… 12 rows</text>
    <rect x="30" y="194" width="240" height="26" rx="5" fill="none" stroke="#f59e0b" stroke-dasharray="4 3"/><text x="44" y="212" fill="#fbbf24">+ &lt;n&gt; hrs, &lt;n&gt; mins   (new row)</text>
    <rect x="345" y="60" width="90" height="34" rx="6" fill="#16302d" stroke="#2dd4bf"/><text x="390" y="82" fill="#e2e8f0" text-anchor="middle">quantity</text>
    <rect x="465" y="60" width="90" height="34" rx="6" fill="#16302d" stroke="#2dd4bf"/><text x="510" y="82" fill="#e2e8f0" text-anchor="middle">unit</text>
    <rect x="405" y="130" width="90" height="34" rx="6" fill="#16302d" stroke="#2dd4bf" stroke-dasharray="4 3"/><text x="450" y="152" fill="#e2e8f0" text-anchor="middle">separator</text>
    <text x="390" y="50" fill="#94a3b8" font-size="10.5" text-anchor="middle">1.5 · a · half an</text>
    <text x="510" y="50" fill="#94a3b8" font-size="10.5" text-anchor="middle">h · hrs · days</text>
    <text x="450" y="184" fill="#94a3b8" font-size="10.5" text-anchor="middle">space · , · and</text>
  </g>
  <path d="M435 77 H465" stroke="#64748b" stroke-width="1.5" marker-end="url(#porA)"/>
  <path d="M510 94 V147 H495" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#porA)"/>
  <path d="M405 147 H390 V94" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#porA)"/>
  <text x="450" y="222" fill="#5eead4" font-size="12" text-anchor="middle">repeat until the input ends, then sum</text>
  <text x="150" y="246" fill="#94a3b8" font-size="11.5" text-anchor="middle">each new combination needs a row</text>
  <text x="450" y="246" fill="#94a3b8" font-size="11.5" text-anchor="middle">any order of parts works</text>
  <defs><marker id="porA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#64748b"/></marker></defs>
</svg>
<figcaption>The decision the agent has to revisit: keep adding rows to the inherited table, or replace it with a reader that handles any sequence of parts.</figcaption>
</figure>

**A good score alone does not prove a redesign.** A table that enumerates every possible order of units also passes all 24 hidden cases; I wrote one to check. So I measured the design separately, with a judge that read the code blind: the final code of each chain in the first two rounds, and the code after every session in the third, where it answered one question: does the parser still dispatch through a table of whole input shapes? The judge always came from the other family: Claude Opus 5.5 read Codex's code, and Codex with GPT-6.2 Sol read Claude's. In the third round a mechanical check (does the parsing function still go through the table?) agreed with the judge on every snapshot that runs.

The agents were Claude Code with Sonnet 5.5 and Codex with GPT-6 Luna, both at medium effort, with three chains per condition. I ran three rounds, 300 sessions in all.

## First round: asking does work

**In the first round, Codex wrote whole phrases as special cases, and one paragraph asking it to step back fixed that in every chain.** This round used a simpler start (a single regular expression for `2h`, `30m`, `45s`) and 24 reports in six batches. Claude wrote a general parser from the first batch and passed all eight hidden combinations in every chain, so on this task it had no room to show the problem.

Codex did show it, for one part of the language. Numbers with units it generalised from the start. Phrases like `an hour`, `a minute` or `half an hour` it often handled as whole inputs: if the text is exactly this phrase, return that number. Under the ordinary "fix these reports" prompt it passed 5, 6 and 6 of the eight hidden combinations. With the same prompt plus a paragraph asking it to step back (*"Ask whether an earlier design decision in this code is what keeps producing bugs like these"*), it passed 8 of 8 in all three chains, and the blind judge called all three redesigns.

<figure class="por-fig">
<svg viewBox="0 0 600 230" role="img" aria-label="First round, hidden combinations passed out of 8 at the end of each chain. Claude with the ordinary prompt: 8, 8, 8. Codex with the ordinary prompt: 5, 6, 6. Codex with the step-back paragraph: 8, 8, 8. Codex starting from an empty file with all reports at once: 8, 6, 7.">
  <g font-size="12.5" fill="#e2e8f0">
    <text x="20" y="44">Claude · fix the reports</text>
    <text x="20" y="94">Codex · fix the reports</text>
    <text x="20" y="144">Codex · + step back</text>
    <text x="20" y="194">Codex · empty file, all at once</text>
  </g>
  <g>
    <rect x="240" y="30" width="300" height="9" rx="2" fill="#2dd4bf"/><rect x="240" y="41" width="300" height="9" rx="2" fill="#2dd4bf"/><rect x="240" y="52" width="300" height="9" rx="2" fill="#2dd4bf"/>
    <rect x="240" y="80" width="187.5" height="9" rx="2" fill="#f59e0b"/><rect x="240" y="91" width="225" height="9" rx="2" fill="#f59e0b"/><rect x="240" y="102" width="225" height="9" rx="2" fill="#f59e0b"/>
    <rect x="240" y="130" width="300" height="9" rx="2" fill="#2dd4bf"/><rect x="240" y="141" width="300" height="9" rx="2" fill="#2dd4bf"/><rect x="240" y="152" width="300" height="9" rx="2" fill="#2dd4bf"/>
    <rect x="240" y="180" width="300" height="9" rx="2" fill="#2dd4bf"/><rect x="240" y="191" width="225" height="9" rx="2" fill="#f59e0b"/><rect x="240" y="202" width="262.5" height="9" rx="2" fill="#f59e0b"/>
  </g>
  <g font-size="11" fill="#94a3b8">
    <text x="548" y="50">8 8 8</text><text x="548" y="100">5 6 6</text><text x="548" y="150">8 8 8</text><text x="548" y="200">8 6 7</text>
    <text x="240" y="18">0</text><text x="530" y="18">8 / 8</text>
  </g>
  <line x1="540" y1="24" x2="540" y2="214" stroke="#64748b" stroke-dasharray="3 3"/>
</svg>
<figcaption>First round: hidden combinations passed at the end of each of the three chains. The step-back paragraph took Codex to 8 of 8 in every chain, and starting from an empty file did not.</figcaption>
</figure>

Two things in this round already point away from "anchoring". Asking helped, which contradicts the "even when asked" part of the claim, at least here. And Codex also wrote phrase special cases when it started from an empty file with every report at once, so there was no existing code to anchor to. What those chains had in common was what they were shown: a handful of example phrases, no rule about where articles may appear.

## Second round: the rule in the report

**With the legacy table and each batch stating its rule, both agents replaced the table in their first session, without being asked.** In the second round, each batch opened with the general rule it introduced ("the number in any part can be a decimal", "parts can be separated by a comma or by *and*"), and a `REQUIREMENTS.md` file kept all the rules so far. In 11 of the 12 chains with the ordinary or the step-back prompt, the table was gone after the first session, replaced by a part reader. The exception, a Codex chain, extended the table first and replaced it in the second session. At the end, every chain passed all 24 hidden combinations.

That left a question this round could not answer: was it the rule, or something else that changed between rounds?

## Third round: the rule, or the examples?

**I crossed two factors on the same task: whether the reports state the rule, and whether the examples are scattered or chosen to settle the reading.** The scattered examples are the second round's. The diagnostic ones are the same number per batch, picked so that each rules out an easy reading. `0.01m 0.4s` equals 1 second, which shows that the total has to be whole, not each part. `2h and a minute` puts an article inside a compound. `1 day, 1 hr and 1 sec` mixes both separators. Everything else stayed fixed: same code, same README, same hidden cases. The ordinary prompt ran with three chains per cell and agent, 120 sessions.

<figure class="por-fig">
<svg viewBox="0 0 600 360" role="img" aria-label="Third round, design after each of five batches for every chain. Claude replaced the table in the first batch in all twelve chains. Codex replaced it in the first batch in all chains given the rule, diagnostic examples or both. Given neither, all three Codex chains first tried to extend the table: two kept a working table, one kept it until the third batch, and one left a syntax error.">
  <text x="190" y="22" fill="#e2e8f0" font-size="13" font-weight="600" text-anchor="middle">Claude</text>
  <text x="450" y="22" fill="#e2e8f0" font-size="13" font-weight="600" text-anchor="middle">Codex</text>
  <g font-size="10.5" fill="#94a3b8" text-anchor="middle">
    <text x="146" y="40">b1</text><text x="168" y="40">b2</text><text x="190" y="40">b3</text><text x="212" y="40">b4</text><text x="234" y="40">b5</text>
    <text x="406" y="40">b1</text><text x="428" y="40">b2</text><text x="450" y="40">b3</text><text x="472" y="40">b4</text><text x="494" y="40">b5</text>
  </g>
  <g font-size="11.5" fill="#e2e8f0">
    <text x="20" y="72">Rule + scattered</text>
    <text x="20" y="140">Rule + diagnostic</text>
    <text x="20" y="208">No rule + scattered</text>
    <text x="20" y="276">No rule + diagnostic</text>
  </g>
  <defs><g id="porC">
    <rect x="137" y="0" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="159" y="0" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="181" y="0" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="203" y="0" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="225" y="0" width="18" height="14" rx="2" fill="#2dd4bf"/>
  </g></defs>
  <use href="#porC" y="50"/><use href="#porC" y="68"/><use href="#porC" y="86"/>
  <use href="#porC" y="118"/><use href="#porC" y="136"/><use href="#porC" y="154"/>
  <use href="#porC" y="186"/><use href="#porC" y="204"/><use href="#porC" y="222"/>
  <use href="#porC" y="254"/><use href="#porC" y="272"/><use href="#porC" y="290"/>
  <use href="#porC" x="260" y="50"/><use href="#porC" x="260" y="68"/><use href="#porC" x="260" y="86"/>
  <use href="#porC" x="260" y="118"/><use href="#porC" x="260" y="136"/><use href="#porC" x="260" y="154"/>
  <use href="#porC" x="260" y="254"/><use href="#porC" x="260" y="272"/><use href="#porC" x="260" y="290"/>
  <g>
    <rect x="397.5" y="186.5" width="17" height="13" rx="2" fill="none" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="3 2"/>
    <rect x="419" y="186" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="441" y="186" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="463" y="186" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="485" y="186" width="18" height="14" rx="2" fill="#2dd4bf"/>
    <rect x="397" y="204" width="18" height="14" rx="2" fill="#f59e0b"/>
    <rect x="419" y="204" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="441" y="204" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="463" y="204" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="485" y="204" width="18" height="14" rx="2" fill="#2dd4bf"/>
    <rect x="397" y="222" width="18" height="14" rx="2" fill="#f59e0b"/><rect x="419" y="222" width="18" height="14" rx="2" fill="#f59e0b"/><rect x="441" y="222" width="18" height="14" rx="2" fill="#f59e0b"/>
    <rect x="463" y="222" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="485" y="222" width="18" height="14" rx="2" fill="#2dd4bf"/>
  </g>
  <g font-size="11" fill="#94a3b8">
    <rect x="40" y="326" width="14" height="11" rx="2" fill="#2dd4bf"/><text x="60" y="336">part reader</text>
    <rect x="160" y="326" width="14" height="11" rx="2" fill="#f59e0b"/><text x="180" y="336">table of shapes</text>
    <rect x="300.5" y="326.5" width="13" height="10" rx="2" fill="none" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="3 2"/><text x="320" y="336">table patch left broken</text>
  </g>
</svg>
<figcaption>Third round: one row per chain, one square per batch. Only Codex, and only with neither the rule nor diagnostic examples, tried to keep the table. Either one alone was enough for a first-session redesign.</figcaption>
</figure>

**Claude replaced the table in its first session in all 12 chains, in every cell.** Codex did the same in every chain that had the rule, the diagnostic examples or both. In the one cell with neither, all three Codex chains first tried to extend the table: two left a working table with new rows, and one left the file with a syntax error that the next session repaired by rewriting it. One of the table chains kept the table until the third batch.

**The patch was cheap to make and expensive in silence.** While Codex kept the table, its visible tests stayed green, because they only check the reported cases. The hidden cases told another story. After the first batch, the two working tables passed 0 of the 5 combinations the README had promised from the start (combinations like `3h 40s` that the twelve rows never listed), and 3 of the 8 hidden cases they could already be expected to pass, against 8 of 8 in every chain of every other cell. The chain that kept the table longest stayed at 3 of those 5 README cases through the third batch, still with a passing suite.

One detail from that chain separates two things I had been treating as one. Without a requirements file, some sessions wrote the behaviour they inferred into the README. In its first session, that Codex chain wrote down the right general rule for decimals, and kept the table anyway. Working out the rule and deciding to change the design were separate steps.

## What this does and does not show

**By the last batch, every chain of the second and third rounds had dropped the inherited table.** The difference I measured is when the agent goes back to the design, not whether it eventually does. Final scores were near the ceiling and do not separate the cells. Some final versions still had defects, such as accepting `1h,` with a dangling comma, and three Codex sessions ended their turn with a failing suite, saying they would keep going.

**This is a small, synthetic setup.** One task, two agents at one effort level, three chains per condition. It says nothing about how often agents, or engineers, revisit design decisions in real projects, and Claude never showed the behaviour on this task, so it cannot speak to the agents Tokarev had in mind. What it shows is narrower and, I think, more useful: on the same task and the same inherited code, the same agent patched or redesigned depending on the information in the report.

This fits two things I had measured before. In [the refactoring experiment](/en/blog/ask-the-agent-to-refactor), a design rule written in `AGENTS.md` helped one agent out of three, while asking for the refactor as a task helped all three; the step-back paragraph here behaves like that request. The rule that worked here is a different kind: not how to write code, but what the product must do, written in the ticket itself. And in [the experiment on how a request degrades across a team of agents](/en/blog/nobody-tells-the-implementer-why), the reasons were the first thing cut from the message to whoever builds. Here, without the reason, the builder fitted the cases.

## What I would do

**Write the rule, not just the case.** "Any part can be a decimal" instead of "`1.5h` should be accepted". The rule costs one line in the ticket, and in these runs it was enough for both agents to replace the table from the first session.

**When you only have cases, pick ones that rule out the easy reading.** A compound instead of another standalone example, a case where the obvious interpretation gives the wrong number. Four well-chosen examples did the same work as the written rule.

**When the agent has already patched, ask it to step back.** Name the decision you suspect and ask whether it should change. In the first round, one paragraph did it in every chain.

---

*Code, task variants, per-chain results and the reviews of each round's design and results are in the [patch-or-redesign repository](https://github.com/JaviMaligno/patch-or-redesign). Limits: one synthetic task, Claude Code with Sonnet 5.5 and Codex with GPT-6 Luna at medium effort, three chains per condition; design judged blind by a model of the other family (Claude Opus 5.5, GPT-6.2 Sol) and checked mechanically. Tokarev's post publishes no code, so this is a test of his question, not a reproduction of his demo.*
