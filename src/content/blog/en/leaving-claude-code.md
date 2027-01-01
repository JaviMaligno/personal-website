---
title: "Leaving Claude Code: What Moves and What Gets Lost"
description: "What would you lose if you left Claude for ChatGPT or Gemini? I ran Codex's official importer on a copy of my own setup to see what it carries over. The files moved. Some of the limits I had set did not."
pubDate: 2027-01-04
tags: ["AI", "Anthropic", "OpenAI", "Gemini", "Agents"]
lang: en
translationKey: leaving-claude-code
heroImage: "/blog/leaving-claude-code.png"
linkedinSummary: |
  Switching AI provider is easier than it looks, and the part that breaks is the part you don't see.

  Claude Code is my favourite tool, and I wanted to know what I would lose if I left it for ChatGPT or Gemini.

  I ran the official importer in OpenAI's Codex on a copy of my own setup. Three minutes later my instructions, my skills and my hooks were on the other side.

  Then I compared the two sides. A rule that stopped the agent from reading a file with passwords was gone. An assistant limited to reading files had lost its list of allowed tools. The notes from my biggest project weren't on the list.

  An importer copies what you wrote. It doesn't check that the new tool behaves the same way.

  If you depend on one AI provider, try this before you need it: import your setup into another one, then test the things the agent must never do. And keep what you'd hate to lose in plain files, in your own repository.
linkedinLinks:
  - label: "What Good Is a Model You Can't Use?"
    url: "https://javieraguilar.ai/en/blog/what-good-is-a-model-you-cant-use"
---

What would I lose if I left Claude for ChatGPT or Gemini? It wouldn't be a small move: Claude Code has been my favourite tool for a long time, and a good part of how I work lives inside it.

A few weeks ago I wrote about [a Claude model that refused to do my work](/en/blog/what-good-is-a-model-you-cant-use), and ended up recommending not to tie a line of work to a single provider. This was a way of finding out how tied I was.

## Why now

**The reason to leave is trust.** In December, researchers found that Claude's desktop app contained [an encrypted module that Anthropic could switch on from its servers](https://github.com/LiteLoaderCC/claude-risk-control-report) to inspect the computer it ran on. I found no earlier notice to users about it.

[Anthropic admits the test](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude). It says it was looking for fraud, that it ran from 15 to 27 December on fewer than 10% of personal accounts, and that it collected device identifiers, hardware details, security and network settings, and whether certain tools were installed. It says it didn't read chats, documents or anything typed, that updating the app removes the code, and that it is deleting the data, except what the law makes it keep. It also admits that its phone apps carried code for a similar test, and that the code "was broader than the test required, and could have allowed for access to data that we did not collect".

The researchers found that the module could also count key presses and mouse events for five seconds, though not which keys, and list open ports. [The Next Web noted](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic) that the count is missing from Anthropic's list. What the code could ask for is documented. What it sent from each computer is not, because the report was encrypted.

Anthropic says the check never ran on Team or Enterprise plans. I have no way of checking that, and by its own account a personal plan on a work computer could have been included. So it doesn't settle the matter for me. Any company has to be able to trust what a supplier installs on its machines. This one installed something, didn't say so, and explained it after being caught.

**Removing that module didn't remove every check.** The app also loads a script from Sift, an outside fraud detection company, through an address that looks like Anthropic's own. David Bellamy, a researcher, found [the title of a private chat about a health question](https://github.com/DavidBellamy/claude-sift-beacon-evidence) among the data it had sent. I looked at the files the app had left on my Mac and found four of those reports, from 11 and 14 December. Each carried 78 fields: my account identifier, the title and address of the page, and details of my screen, processor, graphics and audio that help recognise the computer. The four titles were generic, not from my chats. I can't tell from those files whether others were sent. Anthropic does [list Sift as a supplier](https://trust.anthropic.com/subprocessors) for detecting fraud and abuse. [It has since admitted](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) that it sent Sift the titles of chats, projects and artifacts from June 2024 to December 2026, on all plans, and in some cases the location of the phone. It says this was unintentional, that full conversations weren't shared, though a title can quote a prompt word for word, and that Sift is working with it to delete the data. That page doesn't mention the account identifier or the details that help recognise the computer, which were in the four reports on my Mac.

There is a second accusation, and it is weaker. Three researchers have pointed out overlaps between their unpublished work and things Anthropic did later. [One of them says he cannot prove a connection](https://traictory.com/news/2026-12-30-anthropic-research-copying-accusations), and Anthropic denies the other two cases. OpenAI faced a similar complaint in September. I wouldn't change provider over that alone.

## The models are good enough to leave

**A year ago I'd have said that changing provider meant accepting a clearly worse model. Today I wouldn't.** These are the scores on the [Artificial Analysis index](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1), which combines many tests into one number, each model at the effort level shown, with [what each task of the index costs](https://artificialanalysis.ai/embed/llm-performance-leaderboard):

| Model | Score | Cost per task |
|---|---|---|
| Claude Opus 5.6 (max) | [65](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6) | \$11.54 |
| Claude Opus 5.6 (xhigh) | 62 | \$3.48 |
| OpenAI GPT-6.3 Astra (max) | 61 | \$9.33 |
| Google Gemini 4 Neon (xhigh) | 59 | \$10.79 |
| Google Gemini 4 Carbon (high) | 55 | – |

Opus is ahead, so leaving it has a cost. At its maximum it is also the most expensive of those with a cost listed, but one level down it still scores a little higher than the others for about a third of what they cost.

But a few points on an index don't tell you how a model is to work with. When Cognition moved real sessions of its coding agent from the previous Opus to Neon, [the code was accepted at the same rate and there were fewer complaints that the agent had overstepped](/en/blog/same-score-different-coworker). In my own work I already use Astra more and more. And when I gave [seven models nineteen of my own tasks](/en/blog/the-task-not-the-model), which task it was explained at least ten times more of the difference in corrections than which model did it. None of the models in this table was in that test, so I'll have to repeat it.

## The tool around the model

**What I'll miss is Claude Code, more than Claude.** The program around the model, the harness, decides what the agent sees, what it may touch and what it does when it gets stuck. For me, Claude Code's is still the most comfortable to use, above all for setting things up and for handling subagents, the helpers it hands parts of a job to.

The harness also changes the results. In [one study](https://arxiv.org/abs/2608.26218) with the same model and the same 169 tasks, with little room for context, changing only the harness raised the number solved from 43 to 72. But there is no winner for everything. [Harness-Bench](https://arxiv.org/abs/2605.27922) compared seven harnesses with ten models, and none was the best with all ten. Claude Code came first with one of them and last with another, Kimi-K3, where the open OpenCode came first. Each combination was run only once and there were no Claude models, so I wouldn't read much into small differences.

There are plenty of alternatives. OpenAI has Codex, which I already use every day. Google has Antigravity. Among the open ones are [OpenCode](https://github.com/anomalyco/opencode), [OpenHands](https://github.com/OpenHands/OpenHands), [Goose](https://github.com/aaif-goose/goose) and [Cline](https://github.com/cline/cline).

With the open route, I'd choose task by task. The best open models are still behind the best closed ones overall. In my nineteen tasks, though, three of the four open ones landed in the same band as Opus 5, and only DeepSeek was clearly behind. All of them ran inside Claude Code, so that says something about the models and nothing about the open harnesses, which I haven't measured. For bounded work that is easy to check, I'd consider them today.

Two things weigh more than the scores. **The first is the price.** With the use I make of them, paying for the best models by the token costs far more than a subscription, and not every subscription works outside its own tool. Anthropic [doesn't let other tools use its personal plans on your behalf](https://code.claude.com/docs/en/legal-and-compliance). OpenAI [does let you use your ChatGPT plan](https://learn.chatgpt.com/docs/sign-in-with-chatgpt) in some, OpenCode among them. **The second is what you are allowed to use.** In a heavily regulated sector, not every model is acceptable, however well it scores: it matters who makes it, where it runs and what happens to the data.

## I ran the importer on my own setup

**Both OpenAI and Google now have an official importer for people coming from Claude Code.** In Codex you type `/import`, or open Settings → Import in the ChatGPT desktop app. In Antigravity it is `/migrate-agent-settings` in the desktop app, plus `agy plugin import claude` in the terminal for plugins.

I tested the Codex one, version 0.180.0. First I let it look at my real setup without changing anything. Then I ran the import on a copy with the credentials removed, and compared the two sides file by file. I added two slash commands and a rule forbidding it to read a password file, because I had none of my own to test with.

| What I had | What happened |
|---|---|
| Instructions (`CLAUDE.md`) | Copied to `AGENTS.md`, with some changes to the text |
| 18 skills of my own | All copied, with some changes to the text |
| Hooks, the scripts that run before or after an action | Copied. Codex asks you to review them before they run |
| MCP server, the connection to another tool | Copied, including the variables where its password goes |
| 2 subagents | Copied, but without the list of tools each one may use |
| Slash commands | The simple one became a skill. The one that takes an argument was left out |
| Rule against reading a password file | Not copied |
| Plugins, packages of skills and tools | 13 of 15 arrived |
| Notes Claude keeps about each project | Found for 11 of 29 projects |
| Recent chats | Found 41 |

*For the last two rows, the number is what it found in my real setup. To see how they arrive, I imported a copy of one project: its 103 notes arrived identical, and three conversations kept every message, with the agent's actions turned into text. I ran the import through Codex's programming interface, not by typing `/import`. It took three minutes.*

Copying all that by hand would have taken me an afternoon. The problems are in what doesn't show at first sight:

- **It drops limits.** One of my subagents checks scripts and had a list of tools that only let it read files. It arrived in Codex with the same instructions and without that list. The rule about the password file disappeared. Nothing in the files it created says that anything is missing. [OpenAI's page](https://learn.chatgpt.com/docs/import) does tell you to review permissions, so read it first.
- **It swaps the word "Claude" for "Codex", even where it shouldn't.** One of my skills runs a script stored in its own folder. The importer rewrote the path to `~/.Codex/skills/…` and put the skill somewhere else, so the path leads nowhere.
- **It misses notes.** It only found those of projects with some conversation still on disk. The project with the most notes, 320 files, does have conversations and wasn't on the list either. I don't know why.

From Google I tried the plugin importer, and it brought over 13 of 15. It marked one subagent as installed that Google's own checker then rejects, because it asks for a Claude model. I couldn't test `/migrate-agent-settings`: it is documented for the desktop app, and the terminal version I used, 1.6.7, doesn't recognise it. When I asked for it there anyway, the agent migrated the project folder by its own means: the instructions, two skills and both commands, including the one Codex had left out. [The official command's documentation](https://antigravity.google/docs/migration/claude-code/) is clear about what it leaves out: the hooks and permissions in your settings, Claude's automatic notes and each project's `CLAUDE.md`, which has to be renamed to `AGENTS.md`. It does say that it translates the tools each subagent may use, which is where Codex failed me.

## What has to be moved by hand

**Neither of those importers takes what a team keeps in Claude's cloud.** Gemini can [import Claude chats](https://support.google.com/gemini/answer/16868299), but only between personal accounts and not in the European Economic Area, Switzerland or the UK. For the rest there are equivalents, not copies:

| In Claude | In ChatGPT / Codex | In Google |
|---|---|---|
| Scheduled routines | [Scheduled tasks](https://learn.chatgpt.com/docs/automations), or a [dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), an assistant with its own computer in the cloud | Antigravity automations |
| Artifacts | [Sites](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites), starting from the HTML | Gemini Canvas |
| Projects | ChatGPT Projects | Gemini Notebooks |
| `claude -p`, to run it from a script | `codex exec` | `agy -p` |

If you have to do this with a team, this is the order I'd follow:

1. **List what exists only in Claude.** Notes, personal settings, routines, artifacts. Whatever is in the repository is already safe.
2. **Move the knowledge into the repository.** An `AGENTS.md` and a folder of skills can be read by more than one tool. My global instructions are already one file that Claude Code and Codex share through a link.
3. **Run the importer and compare.** Don't trust the list it shows at the end.
4. **Test the prohibitions first.** Ask the agent to do what it must not do, and see whether it stops.
5. **Switch off the old one last,** and change the passwords it had.

If you're going to keep two tools, [RuleSync](https://github.com/dyoshikawa/rulesync) generates the configuration of each from a single source. I tried it on the same copy, for Codex and Antigravity. It kept the rule about the password file in both, and the command that takes an argument. It also lost the list of tools of each subagent, and it doesn't touch notes or conversations.

## Not swapping one dependency for another

**What matters isn't choosing the right provider, but being able to change without it hurting.** OpenAI and Google could do the same tomorrow. I haven't inspected their apps the way those researchers inspected Claude's. They also collect usage data, and their terms can change too.

That needs a structure and a plan before you need them:

- **What I know lives in my files.** Instructions, skills and notes, as text, in a repository. I had half of it done without having planned it: the skills and instructions moved because they were text. What gave me trouble was what only one tool understands: its permissions, its commands and its notes.
- **Limits are written down and tested in each tool.** In my test some disappeared, and nothing in the imported files said so.
- **Two providers in use at the same time.** Not one in use and another in a drawer: both with real work every week. That way you know what each one does well, and if one fails you, changing is a matter of using the other one more.

Claude Code is still the one I like best. That's a good reason to keep using it, and a bad one to depend on it.

---

*I wrote this with Claude, which is made by Anthropic, the company I'm criticising. That's why Codex, OpenAI's agent, researched the facts separately and reviewed the draft for favouritism. Codex has its own side too: it is one of the tools that gain if you leave Claude.*
