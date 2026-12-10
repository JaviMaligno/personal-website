---
title: "Sometimes the Small Model Is Cheaper, and What Decides It"
description: "I gave the small model a model of its world. In Connect Four, Claude Haiku writing the rules as code and letting a search algorithm play beat Sonnet and Opus per win by thousands of times; with one rare rule missing, a model that passed every test still lost; on a real Terminal-Bench task I could not build one that worked. What decides it is whether the rules can be written down."
pubDate: 2027-01-05
tags: ["AI", "LLM", "Economics", "Agents", "World Models"]
lang: en
translationKey: sometimes-the-small-model-is-cheaper
heroImage: "/blog/sometimes-the-small-model-is-cheaper.png"
repoUrl: "https://github.com/JaviMaligno/code-world-models/tree/exp/claude-cost-per-win"
linkedinSummary: |
  A small model can beat a big one on cost, by a lot, if you stop asking it to think at every step and ask it once to write down how its world works.

  I tried it in Connect Four. Claude Haiku wrote the game's rules as a short program, once, for about a third of a cent. A classic search algorithm then played on that program without calling any model. It won 63 of 100 games against a fixed opponent, at a fraction of a cent per win. Sonnet and Opus choosing every move themselves won 39 and 44, at 58 and 75 cents per win.

  It isn't a free lunch. In an earlier study of mine, a model that passed every test still lost games, because one rare rule was missing and that rule decided the games good players reach. And on a real planning task from Terminal-Bench, two rules were ambiguous in the instructions and I could not get a working model at all.

  The line between the three cases is whether the rules can be written down completely. Board games: yes. Real systems with gaps in the spec: often not.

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

In [the previous article](/en/blog/the-bigger-model-can-be-cheaper) the bigger, pricier model sometimes came out cheaper per finished task, because it burned far fewer tokens to get there. It ended with another way to flip the bill, from the small model's side: give it a model of its environment, so it can work the problem out with ordinary code instead of paying a model at every step.

I tried that in three places. The first time it worked spectacularly, the second time the model passed every check and still lost, and the third time I could not get a usable model at all. So the honest answer is "sometimes yes, sometimes no", and the interesting part is what decides which one you get.

## The idea: write the world down once, then let search play

**A code world model is the rules of an environment written as a program, so a classical planner can look ahead without calling a language model.** The idea comes from DeepMind's [Code World Models for General Game Playing](https://arxiv.org/abs/2510.04542): instead of asking a model to choose every move of a game, you ask it once to write the game as Python (legal moves, what each move does, who has won) and hand that program to [Monte Carlo Tree Search](https://en.wikipedia.org/wiki/Monte_Carlo_tree_search) (MCTS), a search algorithm that plays out many possible continuations and picks the move that does best. I spent part of last summer on this paradigm and wrote [a paper on where it breaks](/en/blog/verified-world-model-still-loses).

The cost argument is simple. A model that plays directly pays for a call on every move of every game. A model that writes the world model pays once; after that, every game is CPU. If the program is right, the small model only has to be good at translating rules into code, which is much easier than playing well.

## Yes: Connect Four, priced at API list prices

**In Connect Four, Haiku writing the rules once and MCTS playing on them cost a fraction of a cent per win; Sonnet and Opus choosing every move cost 58 and 75 cents.** I set it up so the comparison could fail:

- **The world-model arm.** Claude Haiku 5.5, Anthropic's smallest current model, at its default (medium) effort, writes Connect Four as Python from the rules text, refining it until it reproduces its own sample games. I built five independent versions and checked each against the real game on 3,300 positions it had never seen, including the ones a strong planner actually visits. All five passed at the first attempt. MCTS with 400 simulations per move then plays on them.
- **The direct arms.** Sonnet 5.5 at high effort and Opus 5.5 at medium choose every move themselves. They get the full rules, a labelled board, the list of legal moves and one paid retry if they answer with an illegal move. I picked each model's effort before the real games, on twelve held-out puzzles, with a rule written down in advance.
- **The opponent.** MCTS with 200 simulations playing on the true rules, chosen in a pilot so that neither the direct players nor the planner sat at 0% or 100%.
- **The bill.** 100 games per arm, in 50 pairs with the seats swapped. Every call went through Claude Code on my subscription, and I priced the tokens it reported at Anthropic's API list prices, failed calls included. The world model's one-off cost, about \$0.003 per version, is spread over 30 games per version.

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
<figcaption>Up and to the left is better. The world-model arm is more than 3,000 times cheaper per win than Sonnet and Opus and wins more games than either. Haiku at max effort playing directly wins almost every game, at a price per win in the same range as the big models.</figcaption>
</figure>

| Connect Four, 100 games vs MCTS-200 | Wins / draws / losses | Spend on play | Cost per win |
|---|---:|---:|---:|
| Haiku writes the rules, MCTS plays | 63 / 3 / 34 | \$0 (CPU) | \$0.00016 |
| Sonnet 5.5 high, direct | 39 / 3 / 58 | \$22.49 | \$0.58 |
| Opus 5.5 medium, direct | 44 / 0 / 56 | \$33.08 | \$0.75 |
| Haiku 5.5 medium, direct | 23 / 1 / 76 | \$0.82 | \$0.036 |
| Haiku 5.5 max, direct | 98 / 0 / 2 | \$37.89 or more | \$0.39 or more |

**The result passed every check I had fixed before the games.** The paired 95% interval for how much more Sonnet pays per win runs from \$0.40 to \$0.94, and for Opus from \$0.58 to \$0.99; both stay well above zero when I drop any one of the five world-model versions, and when I score every replayed game against the cheaper side. The world model would stay cheaper even if it were used for a single game: one version's \$0.003 spread over its own results still comes to half a cent per win. When the world-model player met Sonnet and Opus directly, it beat Opus 17–12 (one draw) and Sonnet 23–7 over 30 games each.

**Haiku's program played exactly like the real game.** MCTS with the same 400 simulations on the true rules, which I ran as a control, scored the same 63 wins, 3 draws and 34 losses, game for game. All the strength comes from the search; Haiku only had to translate the rules correctly, and it did, five times out of five. In tic-tac-toe, the secondary check, the same arm was again the cheapest per win against every direct player, with most games drawn.

## The objection: Haiku at max effort wins almost everything

**Haiku 5.5 at max effort, choosing every move itself, won 98 of 100 games, but each win cost at least \$0.39, about 2,400 times the world model's.** It is the strongest player in the table and the clearest case of [the previous article's](/en/blog/the-bigger-model-can-be-cheaper) warning that effort is part of the price: at medium effort the same model won 23. If you need to win as often as possible and cost doesn't matter, it is the answer; if you need cheap wins, it isn't.

Its row also carries the run's practical trouble, which I report as it happened:

- **Some of its moves took longer than any limit I had planned for.** Haiku at max effort can think for hundreds of thousands of tokens on a single Connect Four move. I had capped each call at 1,800 seconds and each move at 2,700 including retries. Game 25 of one batch was restarted 14 times without finishing. On 9 December, before the last 15 games of that batch, I raised the limits to 5,400 and 8,100 seconds for those games only, and dated the change in the design document. Both limits changed together, so I can't say which one let those games finish. After the change, two successful calls took about 2,100 seconds each, so under the original cap they would have timed out.
- **The two limits gave similar results.** Under the original limits: 84 wins, 1 loss, \$0.37 per win, counting the \$3.49 spent on game 25's failed attempts. Under the longer ones: 14 wins, 1 loss, \$0.50 per win. Leaving those 15 games out: \$0.33 per win.
- **Its comparison with the world model stays inconclusive by my own rules.** 27 of its 100 games had to be replayed after a timeout, a quota stop, a network drop or an interrupted run, and I had fixed in advance that more than 5% replayed makes a comparison inconclusive. Its cost is also a lower bound: 50 of its calls, most of them timeouts, have no recorded cost. The world model's interval against it is far from zero, but I keep the verdict the rules give.

**Sonnet at max effort was not scored.** It qualified in the effort pilot, solving all twelve puzzles to Sonnet high's eleven, but it would have taken about 80% of the budget, roughly \$770 instead of \$149 at list prices. I dropped it for cost before any scored game, so this says nothing about how well Sonnet max plays. The whole run came to \$143.82 at list prices, a lower bound for the same reason as above, all of it through my subscription.

## Partial: the rule the tests don't see

**A world model can pass every check and still lose, when a rule that rarely shows up in testing decides the games that matter.** That was the subject of [my paper from last summer](/en/blog/verified-world-model-still-loses) ([arXiv:2607.14169](https://arxiv.org/abs/2607.14169)), and it is the middle case here. I took a small chess-like game from the DeepMind paper and added one rule: if a long game reaches the move limit with both generals alive, the side with more material wins. Random play almost never reaches that point; good play reaches it about half the time.

Left out of the rules text, that rule produced a world model that reproduced its sample games perfectly and was at least 98% accurate on the positions the planner visits, and that still lost systematically: a win rate of 0.404 against 0.495 for the correct rules. The cost side of the bargain is unchanged, one cheap synthesis and free play, but what you buy is a player that is wrong exactly where it counts. Cheap per game, worse per win, and nothing in the usual checks warns you.

## No: a real planning task from Terminal-Bench

**On a real Terminal-Bench task, I could not get the small model a world model that worked, so the cost question never got asked.** [Terminal-Bench](https://www.tbench.ai/) is the benchmark of long command-line tasks from the previous article. I picked production-planning, where the agent has to schedule five days of factory orders against machines, stock and expiry dates. It looked made for this: a planning problem with an objective. On the public leaderboard, Opus 5.5 passed it 5 times out of 5 at \$7.31 per attempt, against 2 of 5 for both Haiku and Sonnet.

- **Haiku's executable model passed its own checks and found no valid plan.** Haiku read the task's data and wrote a model of the plant (orders, lines, lots, changeovers) for a search algorithm to plan with. It passed 14 of 14 and 13 of 14 synthetic checks I had written from the public instructions. On the real data the search reached 5 to 8 of the 10 orders the task needs, so it submitted nothing.
- **Two rules decided it, and the instructions leave both open.** Whether an order takes the time of its first operation or of all of them, and whether a group of substitute parts is shared across the whole factory or only within one product. Haiku chose the wrong reading of both. The answers are in the grader's code, so writing them into the instructions would have meant tuning the task to the test. With both fixed in memory, only to diagnose, the 10-order plan exists, and Haiku's search still didn't find it: its estimate of which partial plans were promising steered it the wrong way.
- **A learned world model failed too.** On another task, which Opus and Sonnet passed every time on the leaderboard and Haiku never did, I fine-tuned a small open model (Qwen2.5 with 0.5 billion parameters) to predict what the terminal would print for a proposed command. I had fixed a fidelity exam before using it with Haiku. It passed 5 of 9 checks: it ordered only 53% of pairs of commands correctly against the required 70%, and it predicted success for 83% of commands that had actually failed. I stopped there, as the exam said to.

This doesn't show that world models can't make Haiku cheaper on terminal tasks. It shows that I couldn't build one that was right, for a few dollars of Haiku calls and about nine hours on Kaggle's free GPUs, and that what got in the way was the world itself: rules that aren't fully written down, and outcomes that are hard to predict.

## What decides it

**What decides it is whether the rules can be written down completely, and whether the cases that matter show up when you check them.**

| Case | Rules | What the small model built | Cost per success |
|---|---|---|---|
| Connect Four | Complete, short, in the prompt | An exact copy of the game | Thousands of times lower |
| The rare rule | One decisive rule missing from the text | A model that passes every check and loses | Cheap, but on worse results |
| Terminal-Bench planning | Two rules ambiguous in the instructions | A model with the wrong reading | No comparison possible |

Two more things move the line:

- **How often you reuse it.** Here the model cost a third of a cent and paid for itself in the first game. A world model that takes a large model hours to write needs many decisions to pay back.
- **Whether you can check it where it will be used.** Connect Four could be checked on the positions a strong planner visits. The rare rule hid because the checks came from random play. The terminal had no cheap way to check at all.

## What to take from this

- **Before paying a model for every step of a repetitive decision, ask whether the decision has rules you could write down.** If it does, a small model writing them once and ordinary code doing the search can be thousands of times cheaper, and as strong.
- **Test the world model on the situations good decisions reach, not on random ones.** That is where a missing rule hides.
- **If the rules are ambiguous in the spec, the small model will pick a reading, and you won't know which until it fails.** Clear up the ambiguity in the spec first, from information you'd have in production, not from the grader.
- **Count effort and win rate next to the price.** The same small model at max effort was the best player and the expensive one. Cheapest per win and most wins are different questions.

Together with the previous article, the picture is the same from both sides: the price list doesn't decide the bill. The bigger model wins when it burns far fewer tokens; the smaller one wins when it can turn the problem into code it only has to write once.

---

*Code, design document and full results: [code-world-models, branch exp/claude-cost-per-win](https://github.com/JaviMaligno/code-world-models/tree/exp/claude-cost-per-win). Paper: "When a Verified World Model Still Loses" ([arXiv:2607.14169](https://arxiv.org/abs/2607.14169)). Previous article: [The Bigger Model Can Be the Cheaper One](/en/blog/the-bigger-model-can-be-cheaper).*
