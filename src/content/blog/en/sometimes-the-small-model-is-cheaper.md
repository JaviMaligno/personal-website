---
title: "Sometimes the Small Model Is Cheaper. But What Decides It?"
description: "In Connect Four, Claude Haiku writing the rules once and letting a search algorithm play was thousands of times cheaper per win than Sonnet and Opus. With one rare rule missing, a model that passed every test still lost; on a real Terminal-Bench task I couldn't build one at all. What decides it is whether the rules can be written down."
pubDate: 2027-01-05
tags: ["AI", "LLM", "Economics", "Agents", "World Models"]
lang: en
translationKey: sometimes-the-small-model-is-cheaper
heroImage: "/blog/sometimes-the-small-model-is-cheaper.png"
repoUrl: "https://github.com/JaviMaligno/code-world-models/tree/exp/claude-cost-per-win"
linkedinSummary: |
  Sometimes the small model is cheaper, by a lot. But what decides it?

  I tried it in Connect Four. Instead of asking Claude Haiku to think at every move, I asked it once to write the game's rules as a short program, for about a third of a cent. A classic search algorithm then played on that program without calling any model. It won 63 of 100 games against a fixed opponent, at a fraction of a cent per win. Sonnet and Opus choosing every move themselves won 39 and 44, at 58 and 75 cents per win.

  It isn't a free lunch. In an earlier study of mine, a model that passed every test still lost games, because one rare rule was missing and that rule decided the games good players reach. And on a real planning task from Terminal-Bench, two rules were ambiguous in the instructions and I could not get a working model at all.

  What decides it is whether the rules can be written down completely. Board games: yes. Real systems with gaps in the spec: often not.

  So before paying a large model for every step of a repetitive decision, ask whether the decision has rules you could write down and test. If it does, a small model plus ordinary code may do it for almost nothing.
linkedinLinks:
  - label: "A World Model Can Pass Every Test and Still Lose"
    url: "https://www.javieraguilar.ai/en/blog/verified-world-model-still-loses/"
---

<style>
.ssm-fig { margin: 2rem 0; }
.ssm-fig svg { width: 100%; height: auto; display: block; background: #1a1a24; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; }
.ssm-fig figcaption { color: #94a3b8; font-size: 0.9rem; margin-top: 0.6rem; line-height: 1.5; }
</style>

In [the previous article](/en/blog/the-bigger-model-can-be-cheaper), the bigger, pricier model sometimes came out cheaper per finished task, because it burned far fewer tokens to get there. This one looks at the other side: give the small model a model of its world, so ordinary code can do the work instead of a paid call at every step.

I tried it in three places. Once it worked spectacularly. Once the model passed every check and still lost. Once I couldn't build a usable model at all. So the answer is "sometimes", and the interesting part is what decides it.

## The idea: write the world down once, then let search play

**A code world model is the rules of an environment written as a program, so a classical planner can look ahead without calling a language model.** The idea comes from DeepMind's [Code World Models for General Game Playing](https://arxiv.org/abs/2510.04542). Instead of asking a model to choose every move, you ask it once to write the game in Python (legal moves, what each move does, who has won). Then [Monte Carlo Tree Search](https://en.wikipedia.org/wiki/Monte_Carlo_tree_search) (MCTS), a search algorithm that tries many continuations and picks the best, plays on that program. I spent part of last summer on this and wrote [a paper on where it breaks](/en/blog/verified-world-model-still-loses).

The cost argument is simple. A model that plays directly pays for a call on every move. A model that writes the rules pays once; after that, every game is CPU.

## Yes: Connect Four

**In Connect Four, Haiku writing the rules once and MCTS playing on them cost a fraction of a cent per win. Sonnet and Opus choosing every move cost 58 and 75 cents.** Here is one real game from the run, the world-model player against Opus:

<figure class="ssm-fig">
<img src="/blog/sometimes-the-small-model-is-cheaper-fig-1.gif" width="900" height="600" loading="lazy" style="width:100%;height:auto;display:block;border-radius:8px" aria-label="A Connect Four game replayed move by move. Opus 5.5 (amber) moves first and chooses every move; Haiku's rules plus MCTS (teal) win in 18 moves with a diagonal four. Opus's bill climbs to $0.18 over its 9 moves; the world-model side stays at $0." alt="A Connect Four game replayed move by move: Haiku's rules plus MCTS beat Opus 5.5 in 18 moves; Opus paid $0.18 for its 9 moves.">
<figcaption>Game 2 of the 30 the world-model player played directly against Opus 5.5, rebuilt from the run's logs (the replay ends with the recorded winner and length). Over the 30 games it beat Opus 17–12 with one draw, and Sonnet 23–7.</figcaption>
</figure>

The setup, built so the comparison could fail:

- **The world-model arm.** Claude Haiku 5.5, Anthropic's smallest current model, at its default effort, writes Connect Four in Python from the rules text. I built five independent versions and checked each against the real game on 3,300 unseen positions, including those a strong planner visits. All five passed at the first attempt. MCTS with 400 simulations per move plays on them.
- **The direct arms.** Sonnet 5.5 (high effort) and Opus 5.5 (medium) choose every move, with the full rules, a labelled board, the legal moves and one retry. I picked each effort level beforehand, on twelve held-out puzzles.
- **The opponent and the bill.** 100 games per arm against MCTS with 200 simulations on the true rules, seats swapped in pairs. Calls went through my Claude Code subscription; I priced the tokens at Anthropic's API list prices, failed calls included. Writing the rules cost about \$0.003 per version, spread over its 30 games.

<figure class="ssm-fig">
<svg viewBox="0 0 600 340" role="img" aria-label="Connect Four against MCTS-200, wins out of 100 against cost per win on a log scale. Haiku writing a world model: 63 wins at 0.016 cents per win. Haiku medium playing directly: 23 wins at 3.6 cents. Haiku max: 98 wins at 39 cents or more. Sonnet high: 39 wins at 58 cents. Opus medium: 44 wins at 75 cents.">
  <g font-family="system-ui, sans-serif">
    <text x="20" y="26" fill="#f8fafc" font-size="15" font-weight="600">Connect Four vs MCTS-200: wins against cost per win</text>
    <rect x="60" y="60" width="500" height="230" fill="none" stroke="rgba(255,255,255,0.1)"/>
    <g stroke="rgba(255,255,255,0.06)">
      <line x1="185" y1="60" x2="185" y2="290"/><line x1="310" y1="60" x2="310" y2="290"/><line x1="435" y1="60" x2="435" y2="290"/>
      <line x1="60" y1="180" x2="560" y2="180"/>
    </g>
    <g font-size="10" fill="#94a3b8">
      <text x="54" y="74" text-anchor="end">100</text><text x="54" y="184" text-anchor="end">50</text><text x="54" y="294" text-anchor="end">0</text>
      <text x="60" y="306" text-anchor="middle">$0.0001</text><text x="185" y="306" text-anchor="middle">$0.001</text><text x="310" y="306" text-anchor="middle">$0.01</text><text x="435" y="306" text-anchor="middle">$0.10</text><text x="560" y="306" text-anchor="middle">$1</text>
      <text x="310" y="326" text-anchor="middle">cost per win, API list prices (log scale)</text>
      <text x="22" y="175" transform="rotate(-90 22 175)" text-anchor="middle">wins out of 100</text>
    </g>
    <g font-size="11">
      <circle cx="86" cy="151" r="7" fill="#2dd4bf"/>
      <text x="98" y="140" fill="#5eead4">Haiku writes the rules + MCTS</text>
      <text x="98" y="155" fill="#5eead4">63 wins · $0.00016</text>
      <circle cx="379" cy="239" r="6" fill="#94a3b8"/>
      <text x="370" y="262" fill="#e2e8f0" text-anchor="end">Haiku medium, direct · 23 · $0.036</text>
      <circle cx="509" cy="74" r="6" fill="#94a3b8"/>
      <text x="498" y="78" fill="#e2e8f0" text-anchor="end">Haiku max, direct · 98 · ≥ $0.39</text>
      <circle cx="530" cy="204" r="6" fill="#f59e0b"/>
      <text x="520" y="222" fill="#fbbf24" text-anchor="end">Sonnet high · 39 · $0.58</text>
      <circle cx="546" cy="193" r="6" fill="#f59e0b"/>
      <text x="536" y="186" fill="#fbbf24" text-anchor="end">Opus medium · 44 · $0.75</text>
    </g>
  </g>
</svg>
<figcaption>Up and to the left is better. The world-model arm is more than 3,000 times cheaper per win than Sonnet and Opus, and wins more. Haiku at max effort playing directly wins almost everything, at a big-model price.</figcaption>
</figure>

| Connect Four, 100 games vs MCTS-200 | Cost per win | Wins–draws–losses |
|---|---:|---:|
| Haiku writes the rules, MCTS plays | \$0.00016 | 63–3–34 |
| Sonnet 5.5 high, direct | \$0.58 | 39–3–58 |
| Opus 5.5 medium, direct | \$0.75 | 44–0–56 |
| Haiku 5.5 medium, direct | \$0.036 | 23–1–76 |
| Haiku 5.5 max, direct | \$0.39 or more | 98–0–2 |

**It held up under every check I had fixed in advance.** The 95% interval for how much more Sonnet pays per win runs from \$0.40 to \$0.94, and for Opus from \$0.58 to \$0.99. Both stay well above zero if I drop any of the five versions, or score every replayed game against the cheaper side. Even used for a single game, one version would cost about half a cent per win.

**Haiku's program played exactly like the real game.** MCTS on the true rules, which I ran as a control, scored the same 63 wins, 3 draws and 34 losses, game for game. The strength comes from the search; Haiku only had to translate the rules correctly. In tic-tac-toe, the secondary check, the world model was again the cheapest per win.

## The objection: Haiku at max effort wins almost everything

**Haiku 5.5 at max effort, choosing every move itself, won 98 of 100, but each win cost at least \$0.39, about 2,400 times the world model's.** It's the strongest player in the table and the clearest case of [the previous article's](/en/blog/the-bigger-model-can-be-cheaper) point that effort is part of the price: at medium effort the same model won 23. If you need the most wins and cost doesn't matter, it's the answer. If you need cheap wins, it isn't.

That row was also the hardest to run. Haiku at max effort can think for hundreds of thousands of tokens on one move, and one game was restarted 14 times without finishing under my limits of 1,800 seconds per call and 2,700 per move. On 9 December I raised them to 5,400 and 8,100 seconds for the last 15 games of that batch, and dated the change in the design document; two of the calls that then succeeded took about 2,100 seconds, past the old cap. The price barely moved: \$0.37 per win before the change, \$0.50 after. In all, 27 of its 100 games had to be replayed after timeouts or interruptions, and 50 of its calls have no recorded cost, so \$0.39 is a floor. With that many replays I don't treat it as a clean comparison against the world model, even though the gap is enormous.

**Sonnet at max effort didn't play.** It would have taken about 80% of the budget, roughly \$770 instead of \$149 at list prices, so I dropped it before any scored game; this says nothing about how well it plays. The whole run came to \$143.82 at list prices, also a floor, all on my subscription.

## Partial: the rule the tests don't see

**A world model can pass every check and still lose, when a rule that rarely shows up in testing decides the games that matter.** That was [my paper from last summer](/en/blog/verified-world-model-still-loses) ([arXiv:2607.14169](https://arxiv.org/abs/2607.14169)). I took a small chess-like game from the DeepMind paper and added one rule: if a long game reaches the move limit with both generals alive, the side with more material wins. Random play almost never gets there; good play gets there about half the time.

I first built by hand a model missing that rule: it reproduced its sample games perfectly, was at least 98% accurate on the positions the planner visits, and still lost systematically, with a win rate of 0.404 against 0.495 with the correct rules. A model written by the synthesis pipeline itself, missing the same rule, did worse: 0.345. Still cheap per game, but worse per win, and no usual check warns you.

## No: a real planning task from Terminal-Bench

**On a real Terminal-Bench task, I couldn't give the small model a world model that worked, so the cost question never came up.** [Terminal-Bench](https://www.tbench.ai/) is the benchmark of long command-line tasks from the previous article. I picked production-planning: schedule five days of factory orders against machines, stock and expiry dates. On the public leaderboard, Opus 5.5 passed it 5 times out of 5, at \$7.31 per attempt; Haiku and Sonnet passed it 2 times out of 5.

- **Haiku's model passed its checks and found no plan.** Haiku wrote a model of the plant for a search algorithm to plan with. It passed 14 of 14 and 13 of 14 checks I had written from the public instructions, but on the real data the search placed only 5 to 8 of the 10 orders needed.
- **Two rules decided it, and the instructions leave both open:** whether an order takes the time of its first operation or of all of them, and whether a group of substitute parts is shared across the factory or within one product. Haiku guessed wrong on both. The answers are only in the grader's code. Even with both fixed, just to diagnose, Haiku's search didn't find the 10-order plan.
- **A learned model failed too.** On another task, I fine-tuned a small open model (Qwen2.5, 0.5 billion parameters) to predict what the terminal would print. It failed the exam I had set in advance, 5 of 9 checks: among other things, it predicted success for 83% of commands that had actually failed.

That doesn't show world models can't make Haiku cheaper on terminal tasks. It shows I couldn't build a right one, with a few dollars of Haiku calls and about nine hours of Kaggle's free GPUs, and that what got in the way was the world itself: rules not fully written down, outcomes hard to predict.

## What decides it

**Whether the rules can be written down completely, and whether the cases that matter show up when you check them.**

| Case | Rules | Result |
|---|---|---|
| Connect Four | Complete, short, in the prompt | An exact copy of the game, thousands of times cheaper per win |
| The rare rule | One decisive rule missing from the text | Passes every check and loses: cheap, on worse results |
| Terminal-Bench | Two rules ambiguous in the instructions | The wrong reading, no plan: no cost comparison possible |

Two more things move the line. **Reuse:** here the rules cost a third of a cent and paid for themselves in the first game; a model that takes hours to write needs many decisions to pay back. **Checking where it's used:** Connect Four could be checked on the positions a strong planner visits, while the rare rule hid because the checks came from random play.

## What to take from this

- **Before paying a model for every step of a repetitive decision, ask whether the decision has rules you could write down.** If it does, a small model writing them once plus ordinary search can be thousands of times cheaper, and as strong.
- **Test the world model where good decisions go, not on random situations.** That's where a missing rule hides.
- **Clear up ambiguous rules in the spec before the small model picks a reading for you.**
- **Look at effort and win rate next to the price.** Cheapest per win and most wins are different questions.

Put next to the previous article, the lesson is the same from both sides: the price list doesn't decide the bill. The bigger model wins when it burns far fewer tokens; the smaller one wins when it can turn the problem into code it writes once.

---

*Code, design document and full results: [code-world-models, branch exp/claude-cost-per-win](https://github.com/JaviMaligno/code-world-models/tree/exp/claude-cost-per-win). Paper: "When a Verified World Model Still Loses" ([arXiv:2607.14169](https://arxiv.org/abs/2607.14169)). Previous article: [The Bigger Model Can Be the Cheaper One](/en/blog/the-bigger-model-can-be-cheaper).*
