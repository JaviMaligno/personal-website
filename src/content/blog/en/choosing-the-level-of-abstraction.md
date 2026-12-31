---
title: "LLMs Can Abstract. Choosing the Level Is the Hard Part"
description: "A post I read says abstract thinking remains elusive for LLMs. In the formalization of my PhD paper the agent climbed to the general case in under two hours, once I asked for it. What it didn't do was decide that the level mattered, and in my philosophy project it missed in both directions."
pubDate: 2027-01-16
tags: ["AI", "Agents", "Abstraction", "Mathematics", "Philosophy"]
lang: en
translationKey: choosing-the-level-of-abstraction
heroImage: "/blog/choosing-the-level-of-abstraction.png"
linkedinImage: "/blog/choosing-the-level-of-abstraction-fig-2.png"
linkedinSummary: |
  Can LLMs think abstractly? I think that question hides a more useful one: who decides how abstract the work should be?

  I had agents turning my PhD paper into machine-checked mathematics. One of them proved a result for operations with up to three inputs and told me it was a reasonable place to stop. The general case, it said, was another big block of work.

  I asked for the general case. It was merged in under two hours, at about the same size as the small cases. And the small cases then came out of it for free, without an assumption they had needed before.

  So it could climb. It just didn't think the climb was needed. And more abstract is not always better: another definition was so permissive that it accepted squaring a number as if it were a linear map. The formulas were right and the concept was wrong.

  The level comes from what the thing is for, and that is usually written nowhere the model can see. When there is a reference to compare against, a second model catches the mismatch very well. When there isn't, you are the reference.

  Before you accept "this covers it" from an agent, ask two things. Which cases did you leave out? And what does this accept that it should reject?
linkedinLinks:
  - label: "Tero Heinonen's post"
    url: "https://www.linkedin.com/posts/teroheinonen_abstract-thinking-remains-elusive-for-llms-activity-7542828042403041280-7giW"
  - label: "Ask the agent to refactor"
    url: "https://www.javieraguilar.ai/en/blog/ask-the-agent-to-refactor/"
---

Tero Heinonen wrote [a post](https://www.linkedin.com/posts/teroheinonen_abstract-thinking-remains-elusive-for-llms-activity-7542828042403041280-7giW) that opens like this: "Abstract thinking remains elusive for LLMs. No wonder; it is hard for humans too." The post describes a development process that works very well for a technical audience, and how hard it is to get a model to abstract it into something others can use. It quotes Claude Opus 5.6 explaining its own failure: "I understand the levels when I think about them, but I slip when I build." It concludes that models already beat us at managing complexity, and that humans remain "the apex abstractors for the time being".

I recognise the slip. I have written about abstraction in code before: [agents gather repeated logic into one place when you ask them to](/en/blog/ask-the-agent-to-refactor/), and much less when you only write the rule down. But removing copies is the most modest form of abstraction. I have two projects where it goes much further, so I went back through their sessions, in Claude Code and in Codex. One is the formalization of my PhD paper. The other is [a philosophical ontology](https://github.com/JaviMaligno/god-ontology), an inquiry into what exists and what depends on what.

**What I found is not a model that can't abstract. It is a model that doesn't know which level the work needs.**

## What abstraction hides

Months ago, in one of the first conversations of the ontology, I was arguing with the model about whether reality is simple because mathematics looks simple. I told it that this apparent simplicity "is nothing more than a product of abstraction". In [group theory](https://en.wikipedia.org/wiki/Group_theory), one symbol for the inverse packs a whole concept. In [homology](https://en.wikipedia.org/wiki/Homology_%28mathematics%29), one symbol holds an entire group. The complexity is still there. We compress it because our minds need concepts to work with.

**So abstracting means choosing which differences to forget.** Forget too few and you have a list of cases. Forget too many and you have a word that no longer says anything. The right amount depends on what you want the concept for, and that is the part that turned out to be hard to delegate.

## A reasonable place to stop

In December I set agents to translate [the paper from my PhD](https://arxiv.org/abs/2307.11414) into Lean, a language in which a program checks every step of a proof. I tell that story in [another article](/en/blog/ai-rechecks-settled-mathematics/). Here I care about one day.

The paper deals with operations that take any number of inputs. One Claude agent coordinated the work and others wrote the proofs. On the morning of the 14th, the coordinator reported that a key result was proved for operations with up to three inputs. Beyond that, it said, each extra input multiplied the work. "It seems to me a reasonable place to stop, but it's your decision."

I answered that I wanted the general case too. It was merged 1 hour and 51 minutes later. It took 2,304 lines. The two previous batches, which contained the versions up to three, had taken 2,185 between them.

It happened twice more that day:

<style>
.lvl-fig{background:#1a1a24;border:1px solid rgba(255,255,255,0.1);border-radius:1rem;padding:1.25rem 1.25rem .5rem;margin:2rem 0}
.lvl-fig svg{display:block;width:100%;height:auto;font-family:'Inter',-apple-system,system-ui,sans-serif}
.lvl-fig figcaption{color:#94a3b8;font-size:.85rem;margin:.9rem .25rem;text-align:center;line-height:1.55}
</style>

<figure class="lvl-fig">
<svg viewBox="0 0 600 306" role="img" aria-label="Three times on one day the agent stopped at a concrete level, I asked for the general one, and it was built. Operations with up to three inputs became any number of inputs in 1 hour 51 minutes. Families of formulas became constructed objects in 1 hour 18 minutes. Concrete cases got the first part of their abstract layer in 2 hours 33 minutes.">
  <g font-size="12" font-weight="600" text-anchor="middle"><text x="105" y="22" fill="#94a3b8">where it stopped</text><text x="300" y="22" fill="#fbbf24">what I said</text><text x="495" y="22" fill="#5eead4">what it then built</text></g>
  <rect x="10" y="38" width="190" height="68" rx="8" fill="#232334" stroke="#64748b"/>
  <rect x="400" y="38" width="190" height="68" rx="8" fill="#232334" stroke="#2dd4bf"/>
  <path d="M206 82 H386" stroke="#f59e0b" stroke-width="1.5"/><path d="M386 77 L395 82 L386 87 Z" fill="#f59e0b"/>
  <g font-size="12" text-anchor="middle"><text x="105" y="67" fill="#e2e8f0">up to 3 inputs</text><text x="105" y="86" fill="#94a3b8" font-size="11">“a reasonable place to stop”</text><text x="300" y="70" fill="#fbbf24" font-size="11">the general case too</text><text x="300" y="100" fill="#e2e8f0" font-size="12" font-weight="600">1 h 51 min</text><text x="495" y="67" fill="#e2e8f0">any number of inputs</text><text x="495" y="86" fill="#94a3b8" font-size="11">one theorem</text></g>
  <rect x="10" y="126" width="190" height="68" rx="8" fill="#232334" stroke="#64748b"/>
  <rect x="400" y="126" width="190" height="68" rx="8" fill="#232334" stroke="#2dd4bf"/>
  <path d="M206 170 H386" stroke="#f59e0b" stroke-width="1.5"/><path d="M386 165 L395 170 L386 175 Z" fill="#f59e0b"/>
  <g font-size="12" text-anchor="middle"><text x="105" y="155" fill="#e2e8f0">families of formulas</text><text x="105" y="174" fill="#94a3b8" font-size="11">“not unless you ask”</text><text x="300" y="158" fill="#fbbf24" font-size="11">why not as objects?</text><text x="300" y="188" fill="#e2e8f0" font-size="12" font-weight="600">1 h 18 min</text><text x="495" y="155" fill="#e2e8f0">the objects themselves</text><text x="495" y="174" fill="#94a3b8" font-size="11">with their maps</text></g>
  <rect x="10" y="214" width="190" height="68" rx="8" fill="#232334" stroke="#64748b"/>
  <rect x="400" y="214" width="190" height="68" rx="8" fill="#232334" stroke="#2dd4bf"/>
  <path d="M206 258 H386" stroke="#f59e0b" stroke-width="1.5"/><path d="M386 253 L395 258 L386 263 Z" fill="#f59e0b"/>
  <g font-size="12" text-anchor="middle"><text x="105" y="243" fill="#e2e8f0">the concrete cases</text><text x="105" y="262" fill="#94a3b8" font-size="11">“infrastructure, not content”</text><text x="300" y="246" fill="#fbbf24" font-size="11">my thesis has proofs there</text><text x="300" y="276" fill="#e2e8f0" font-size="12" font-weight="600">2 h 33 min</text><text x="495" y="243" fill="#e2e8f0">the abstract layer</text><text x="495" y="262" fill="#94a3b8" font-size="11">first part of it</text></g>
</svg>
<figcaption>14 December, a single day. Times run from my message to the merge. Climbing was fast each time. What was missing was the decision to climb.</figcaption>
</figure>

The third one is the most telling. The agent had left the paper's categories out of scope because they were "infrastructure, not content". I reminded it that my thesis has proofs in that part. It checked and answered that the abstract layer wasn't done: "What is formalized are its concrete cases."

**The general version was also better.** The proofs for two and three inputs had needed an extra assumption about the data. Later that day those results were rederived as special cases of the general one, and the assumption was gone. The small cases had been carrying a condition that came from how they were proved, and nobody could see that from inside them.

In fairness to the agent, starting with small cases is what a mathematician does, and it told me clearly what was missing. It also abstracts well without me: the day before, Claude had proposed a single notion of degree that covered both settings of the paper at once, and 205 files now rest on it. The ability was there. What it lacked was a reason to think that three wasn't enough.

## Too abstract fails too

If models simply fell back to the specific, the remedy would be to push them upwards. But they also miss in the other direction.

Codex reviewed each batch, comparing what Claude had built with what the paper says. In one review it looked at a definition of a map between two structures. The equations were right. Then it tried a function that squares its input, and the definition accepted it. Those maps have to respect addition, and squaring doesn't: (1 + 1)² is 4, while 1² + 1² is 2. The definition checked the formulas and forgot to ask that the function be of the right kind.

<figure class="lvl-fig">
<svg viewBox="0 0 600 262" role="img" aria-label="Three panels with the same dashed circle, the intended concept. Too specific: what was built is a small circle inside it, covering 1, 2 and 3 but leaving out 4. Right level: both coincide. Too permissive: what was built is larger than the intended concept and lets in x squared.">
  <text x="102" y="22" text-anchor="middle" fill="#e2e8f0" font-size="13" font-weight="600">Too specific</text>
  <circle cx="102" cy="122" r="32" fill="#64748b" fill-opacity="0.22" stroke="#64748b" stroke-width="1.5"/>
  <circle cx="102" cy="122" r="58" fill="none" stroke="#e2e8f0" stroke-width="1.5" stroke-dasharray="5 4"/>
  <text x="102" y="228" text-anchor="middle" fill="#94a3b8" font-size="11">true, but leaves out</text><text x="102" y="244" text-anchor="middle" fill="#94a3b8" font-size="11">cases you meant</text>
  <text x="300" y="22" text-anchor="middle" fill="#e2e8f0" font-size="13" font-weight="600">The right level</text>
  <circle cx="300" cy="122" r="58" fill="#2dd4bf" fill-opacity="0.22" stroke="#2dd4bf" stroke-width="1.5"/>
  <circle cx="300" cy="122" r="58" fill="none" stroke="#e2e8f0" stroke-width="1.5" stroke-dasharray="5 4"/>
  <text x="300" y="228" text-anchor="middle" fill="#94a3b8" font-size="11">what was built is</text><text x="300" y="244" text-anchor="middle" fill="#94a3b8" font-size="11">what was meant</text>
  <text x="498" y="22" text-anchor="middle" fill="#e2e8f0" font-size="13" font-weight="600">Too permissive</text>
  <circle cx="498" cy="122" r="82" fill="#f59e0b" fill-opacity="0.22" stroke="#f59e0b" stroke-width="1.5"/>
  <circle cx="498" cy="122" r="58" fill="none" stroke="#e2e8f0" stroke-width="1.5" stroke-dasharray="5 4"/>
  <text x="498" y="228" text-anchor="middle" fill="#94a3b8" font-size="11">covers everything, and lets</text><text x="498" y="244" text-anchor="middle" fill="#94a3b8" font-size="11">in what should not pass</text>
  <text x="102" y="126" text-anchor="middle" fill="#e2e8f0" font-size="12">1, 2, 3</text><circle cx="98" cy="77" r="3" fill="#fbbf24"/><text x="105" y="82" fill="#fbbf24" font-size="12">4</text>
  <text x="300" y="126" text-anchor="middle" fill="#e2e8f0" font-size="12">1, 2, 3, 4…</text><text x="498" y="126" text-anchor="middle" fill="#e2e8f0" font-size="12">2x, 3x…</text><circle cx="548" cy="72" r="3" fill="#fbbf24"/><text x="538" y="68" text-anchor="middle" fill="#fbbf24" font-size="12">x²</text>
</svg>
<figcaption>Dashed: the concept you mean. Filled: what gets built. More abstract is not automatically better, and you can only tell the panels apart if you know where the dashed line is.</figcaption>
</figure>

Programmers know this one: it's the type that accepts any function, or the interface so generic that it no longer promises anything. **It looks like abstraction, but it has forgotten a difference that mattered.**

## When there is nothing to compare with

In the formalization, there was a text to compare against. In the ontology there isn't one, and there the model misses in both directions.

Early on, I was discussing what it would mean for an agent to choose this universe and not another. I argued that whatever the agent left undecided would be down to chance, and as an example of something it might want I mentioned a universe with autonomous agents. The model took the example as the subject and put the chance there: the agent wants autonomous agents, and they then appear with some probability. It even wrote 0.4, a number it made up as an illustration. I had to tell it that "this was just an example". Many universes could contain autonomous agents, and the chance I meant was which of them you get. My question was one level up: what is the smallest set of properties that singles out one universe? It then answered at that level and went further than I had, separating three things one could choose: a complete history, the laws that generate it, or a principle that the laws must satisfy.

At other times it goes too high. It has offered me a technical term as if it were an explanation, and I have had to ask what it means in ordinary words. It has also turned a tentative hypothesis of mine into a universal claim and then refuted the claim.

And sometimes it catches the slip itself. We had written that everything concrete depends *necessarily* on one foundation. In a later audit, the model pointed out that our reasons only covered what actually exists, and that "there isn't one" is not the same as "there couldn't be one". That is as clean a distinction of levels as I could ask of anyone.

## Where the level comes from

Put together, these cases suggest a different reading of the post. **The right level is not a property of the text or the code in front of the model. It comes from what the thing is for.** "Up to three inputs" is an excellent result if you want to test an idea, and an incomplete one if you want to formalize a paper that says "any number".

That explains why a second model helped so much with the mathematics. Codex noticed, for instance, that a result had been proved in a way that only worked over the integers, when the paper allows more general numbers. It didn't need to be a better abstractor than Claude: it had the paper next to the code and the job of comparing them. With a reference, a model detects a wrong level very well.

In philosophy, the reference was me. And in a product like Heinonen's, I suspect it is in the head of whoever knows the customers, which is exactly where the model can't look.

It isn't easy for people either. According to [the library we built on](https://github.com/landonfox00/lean-operads), five earlier attempts to add these same structures to Lean's main mathematical library were closed, and its maintainers warned that they would be hard "to get working in the right generality". They are experts, and they are talking about choosing the level.

## What I do now

- **I say what it is for before saying what to build.** "Formalize this result" admits three inputs. "Formalize it as the paper states it, because others will build on it" doesn't.
- **When an agent says it's enough, I ask what it left out**, and what the general version would really cost. That day, it came to about as much code as the small cases.
- **I ask for two tests of every abstraction:** a new case that must fit without touching it, and a wrong one that it must reject. One of the comments on Heinonen's post suggests the first: invent a second customer whose process shares no stage with yours, and see whether the core has to change.
- **I label my examples.** "This is an example, the question is the other one" saves a whole round.
- **I give a second model the reference and the result**, and I ask whether they are at the same level, not whether the result is correct.

I don't know whether humans will remain the apex abstractors. In my sessions, the model climbed as soon as someone pointed upwards, and sometimes it climbed alone. My contribution was smaller than abstracting, and I think harder to replace: knowing why three wasn't enough.

---

*These are two projects of mine and episodes I chose while rereading the sessions, not a measurement: they show that these failures happen, not how often. Several models took part: Claude in the formalization, GPT-6.3 Astra (through Codex) as its reviewer, and ChatGPT, Codex and Claude at different moments of the ontology.*
