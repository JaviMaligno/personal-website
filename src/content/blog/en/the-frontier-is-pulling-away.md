---
title: "The Frontier Is Pulling Away. Your Task May Not Need It."
description: "If last year's best AI model already did your task well enough, today you can do it with an open model, perhaps even on a laptop. The leaders' average advantage grew in 2026, but every task that gets solved makes that advantage worth less."
pubDate: 2027-01-03
tags: ["AI", "Open Models", "Local AI", "Anthropic", "Regulation"]
lang: en
translationKey: the-frontier-is-pulling-away
heroImage: "/blog/the-frontier-is-pulling-away.png"
linkedinSummary: |
  If an AI model did your task well enough a year ago, you may no longer need a closed model to do it.

  A level of capability that only a closed model had in December 2025 was in one you can download seven months later, and in one that runs on a good laptop after twelve.

  The best models moved on too. I compared them using Epoch AI's public scores, and in points their average advantage was bigger in 2026 than in the two years before.

  But that advantage only counts where the task still needs it. Once a job is done well, a better model adds little. The more tasks reach that point, the less it is worth paying for the very best.

  The gap still matters for what no model does well yet, and for who gets to close it. The article covers that as well, including the rules Anthropic is asking for and why I see a conflict of interest there.

  So before you pay for this month's best model, take one task you already solved last year and try it with an open one.
linkedinLinks:
  - label: "What Good Is a Model You Can't Use?"
    url: "https://javieraguilar.ai/en/blog/what-good-is-a-model-you-cant-use"
---

<style>
.fpa-fig { margin: 2rem 0; }
.fpa-fig svg { width: 100%; height: auto; display: block; background: #1a1a24; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; }
.fpa-fig figcaption { color: #94a3b8; font-size: 0.9rem; margin-top: 0.6rem; line-height: 1.5; }
</style>

You can now download an AI model, turn off the Wi-Fi and have it write code on your laptop. It needs a good laptop, but it comes close to the best model you could rent a year ago.

The best models haven't been waiting, and in 2026 their average advantage grew. That is the part that gets the attention, and I've measured it. But I think something else matters more: if a model did your task well enough a year ago, you probably no longer need a closed one to do it.

## Three frontiers

**There isn't one frontier of AI capability, there are three.** I've used the word before for [the trade between cost, quality and speed](/en/blog/there-is-no-best-model). Here it means something simpler: the most capable model of each kind.

- **Closed.** The best model you can use through a company's app or service. You never have the model itself.
- **Open.** The best model you can download and run yourself. The top ones need a server, and some licences limit commercial use.
- **Laptop.** The best open model small enough for a good laptop.

To compare them I used the [Epoch Capabilities Index](https://epoch.ai/eci), or ECI, which turns the results of many tests into one score. Epoch AI, a research organisation, publishes the data. For a sense of scale, Claude 3.5 Sonnet, from 2024, has 130 points and GPT-5, from 2025, has 150.

For the laptop I followed [Epoch's analysis of 22 December](https://epoch.ai/data-insights/laptop-open-models-eci-gap): models under 40 billion parameters. Epoch tested three of the latest on a MacBook Pro with 48 GB of memory. That machine costs \$3,299, so this is a good laptop, not everybody's.

<figure class="fpa-fig">
<svg viewBox="0 0 600 336" role="img" aria-label="Capability of the best closed, best open and best laptop-sized model from 2024 to 2026. All three lines rise. The closed line ends at 174.7, the open line at 161.1 and the laptop line at 156.8.">
  <g font-family="system-ui,-apple-system,sans-serif">
    <line x1="50" y1="263" x2="530" y2="263" stroke="rgba(255,255,255,0.08)"/><text x="42" y="267" text-anchor="end" fill="#94a3b8" font-size="11">120</text>
    <line x1="50" y1="189" x2="530" y2="189" stroke="rgba(255,255,255,0.08)"/><text x="42" y="193" text-anchor="end" fill="#94a3b8" font-size="11">140</text>
    <line x1="50" y1="114" x2="530" y2="114" stroke="rgba(255,255,255,0.08)"/><text x="42" y="118" text-anchor="end" fill="#94a3b8" font-size="11">160</text>
    <line x1="50" y1="40" x2="530" y2="40" stroke="rgba(255,255,255,0.08)"/><text x="42" y="44" text-anchor="end" fill="#94a3b8" font-size="11">180</text>
    <text x="50" y="322" fill="#94a3b8" font-size="11.5">2024</text>
    <text x="212" y="322" fill="#94a3b8" font-size="11.5">2025</text>
    <text x="373" y="322" fill="#94a3b8" font-size="11.5">2026</text>
    <text x="50" y="20" fill="#94a3b8" font-size="11.5">capability (ECI points)</text>
    <path d="M50,252.6 H60.6 V244.4 H76.1 V240.9 H93.8 V239.6 H108.8 V231.1 H125.6 V225.7 H162.8 V213.0 H162.8 V206.5 H205.3 V184.8 H235.8 V183.9 H251.3 V172.6 H258.4 V169.8 H258.4 V163.0 H282.7 V161.4 H308.4 V151.4 H335.3 V145.9 H353.9 V141.4 H364.1 V135.2 H364.1 V124.6 H401.3 V122.9 H401.3 V113.2 H422.9 V103.1 H443.7 V100.8 H463.6 V98.5 H480.9 V91.0 H481.8 V79.3 H511.4 V69.4 H525.6 V59.8 H530.0 V59.7 H530.0" fill="none" stroke="#f59e0b" stroke-width="2.4"/>
    <text x="538" y="64" fill="#f59e0b" font-size="13" font-weight="700">174.7</text>
    <line x1="330" y1="236" x2="352" y2="236" stroke="#f59e0b" stroke-width="2.4"/><text x="360" y="240" fill="#e2e8f0" font-size="12">best closed model</text>
    <path d="M50,287.3 H97.3 V266.2 H97.8 V257.0 H119.9 V252.7 H140.2 V244.0 H140.2 V232.3 H203.1 V226.8 H209.3 V219.3 H220.3 V193.6 H276.9 V185.4 H302.6 V175.3 H331.8 V172.1 H348.6 V167.1 H359.7 V166.5 H384.9 V157.1 H415.9 V150.1 H421.6 V145.8 H446.8 V140.3 H460.1 V120.4 H501.2 V118.9 H503.9 V110.3 H530.0" fill="none" stroke="#2dd4bf" stroke-width="2.4"/>
    <text x="538" y="114" fill="#2dd4bf" font-size="13" font-weight="700">161.1</text>
    <line x1="330" y1="256" x2="352" y2="256" stroke="#2dd4bf" stroke-width="2.4"/><text x="360" y="260" fill="#e2e8f0" font-size="12">best open model</text>
    <path d="M100.0,277.1 H127.4 V266.4 H203.1 V226.8 H239.8 V202.1 H264.1 V200.8 H304.8 V195.7 H397.3 V174.2 H413.6 V166.8 H422.5 V163.8 H472.9 V148.8 H516.3 V147.9 H528.7 V133.7 H528.7 V126.1 H530.0" fill="none" stroke="#e2e8f0" stroke-width="2.4"/>
    <text x="538" y="134" fill="#e2e8f0" font-size="13" font-weight="700">156.8</text>
    <line x1="330" y1="276" x2="352" y2="276" stroke="#e2e8f0" stroke-width="2.4"/><text x="360" y="280" fill="#e2e8f0" font-size="12">best laptop model</text>
  </g>
</svg>
<figcaption>Every step is a new record. All three lines climb, and in points the closed one has pulled further ahead. The last jump of the laptop line is Muse Glimmer 1.5, released by Meta on 18 December.</figcaption>
</figure>

As of 21 December, the best laptop model is Meta's Muse Glimmer 1.5. The compressed version, the one you would actually run, scores 154.8. A year ago the best model you could rent was OpenAI's GPT-5.2 Pro, with 157.2, and the standard GPT-5.2 had 154.4. **A laptop now comes close to what the best cloud models did a year ago.**

## What matters is your task

**If last year's best model already did your task well enough, you no longer depend on the closed ones for it.** A better model can't add much to a job that is already done well. So the distance that matters isn't from your laptop to the frontier. It is from your laptop to what your task needs.

<figure class="fpa-fig">
<svg viewBox="0 0 600 162" role="img" aria-label="The same level of capability arrived three times: in a closed model in December 2025, in an open model seven months later, in July 2026, and in a laptop model twelve months later, in December 2026.">
  <g font-family="system-ui,-apple-system,sans-serif">
    <text x="24" y="28" fill="#94a3b8" font-size="12">first model to reach the level of GPT-5.2 (154.4 points)</text>
    <line x1="60" y1="92" x2="520" y2="92" stroke="#64748b" stroke-width="2"/>
    <circle cx="60" cy="92" r="9" fill="#f59e0b"/><text x="24" y="70" text-anchor="start" fill="#f8fafc" font-size="14" font-weight="700">Best closed model</text><text x="24" y="124" text-anchor="start" fill="#e2e8f0" font-size="12.5">December 2025</text><text x="24" y="142" text-anchor="start" fill="#94a3b8" font-size="12"></text>
    <circle cx="328" cy="92" r="9" fill="#2dd4bf"/><text x="328" y="70" text-anchor="middle" fill="#f8fafc" font-size="14" font-weight="700">Best open model</text><text x="328" y="124" text-anchor="middle" fill="#e2e8f0" font-size="12.5">July 2026</text><text x="328" y="142" text-anchor="middle" fill="#94a3b8" font-size="12">7 months later</text>
    <circle cx="520" cy="92" r="9" fill="#e2e8f0"/><text x="576" y="70" text-anchor="end" fill="#f8fafc" font-size="14" font-weight="700">Laptop model</text><text x="576" y="124" text-anchor="end" fill="#e2e8f0" font-size="12.5">December 2026</text><text x="576" y="142" text-anchor="end" fill="#94a3b8" font-size="12">12 months later</text>
  </g>
</svg>
<figcaption>The same level, three times. First you can only rent it, then you can download it, then it fits on a laptop.</figcaption>
</figure>

The score sums up many tests, so reaching the same level doesn't guarantee the same result on your task. You have to try it. But the order repeats: what only a closed model could do ends up in one you can download.

I've seen a task reach that point in my own work. In [the classifier I compared two models on](/en/blog/there-is-no-best-model), the newer one cost ten times more per token, and both got the same six cases out of six right. Both were closed models, and I haven't tried a laptop one there. But on those cases a more capable model no longer bought me better answers.

**The more tasks reach that point, the less the best model's advantage is worth.** It will still be worth paying for the hard ones, those no model does well yet. That is where the gap counts.

## The average gap grew in 2026

**In points, 2026 had the widest average gap of the three years, for open models and for laptop models.** I compared the best closed model of each day with the best open one and the best laptop one, over the same months of each year.

<figure class="fpa-fig">
<svg viewBox="0 0 600 190" role="img" aria-label="Average distance to the best closed model, April to December of each year. For open models: 5.7 points in 2024, 6.8 in 2025 and 10.0 in 2026. For laptop models: 13.0, 12.1 and 17.9.">
  <g font-family="system-ui,-apple-system,sans-serif">
    <text x="24" y="26" fill="#94a3b8" font-size="12">average distance to the best closed model, in points</text>
    <text x="24" y="54" fill="#f8fafc" font-size="14" font-weight="700">Best open model</text>
    <text x="24" y="87" fill="#94a3b8" font-size="12">2024</text><rect x="62" y="70" width="58" height="24" rx="3" fill="#2dd4bf" fill-opacity="0.45"/><text x="128" y="87" fill="#f8fafc" font-size="13">5.7</text>
    <text x="24" y="123" fill="#94a3b8" font-size="12">2025</text><rect x="62" y="106" width="69" height="24" rx="3" fill="#2dd4bf" fill-opacity="0.45"/><text x="139" y="123" fill="#f8fafc" font-size="13">6.8</text>
    <text x="24" y="159" fill="#94a3b8" font-size="12">2026</text><rect x="62" y="142" width="102" height="24" rx="3" fill="#2dd4bf" fill-opacity="1"/><text x="172" y="159" fill="#f8fafc" font-size="13">10.0</text>
    <text x="312" y="54" fill="#f8fafc" font-size="14" font-weight="700">Best laptop model</text>
    <text x="312" y="87" fill="#94a3b8" font-size="12">2024</text><rect x="350" y="70" width="132" height="24" rx="3" fill="#e2e8f0" fill-opacity="0.45"/><text x="490" y="87" fill="#f8fafc" font-size="13">13.0</text>
    <text x="312" y="123" fill="#94a3b8" font-size="12">2025</text><rect x="350" y="106" width="123" height="24" rx="3" fill="#e2e8f0" fill-opacity="0.45"/><text x="481" y="123" fill="#f8fafc" font-size="13">12.1</text>
    <text x="312" y="159" fill="#94a3b8" font-size="12">2026</text><rect x="350" y="142" width="182" height="24" rx="3" fill="#e2e8f0" fill-opacity="1"/><text x="540" y="159" fill="#f8fafc" font-size="13">17.9</text>
  </g>
</svg>
<figcaption>Average from 23 April to 21 December, the period for which all three years have a laptop model in Epoch's data.</figcaption>
</figure>

Not every way of looking at it agrees, and it's worth knowing where:

- **On 21 December the laptop was a little closer than a year earlier:** 17.9 points against 19.1. Four days before, it was 23.7 points behind. The next day Meta released its model and closed almost six points at once.
- **In months, 2024 was worse.** Today's best open model scores about what the best closed ones did eight months ago. For the laptop it is about twelve. In 2024 both averages were longer.

The scores are estimates with a margin of error. I repeated the calculation 300 times, moving the scores around according to that margin, and 2026 still had the widest average gap in all of them for open models and in 297 for laptop models. It is a rough check, because it treats the errors as independent.

A different measure points the same way for open models. On Arena, where people vote for the better of two answers, the lead of the best closed model went from 174 points in May 2023 to 7 in August 2024, and back up to 49 in March 2026, according to [Stanford's AI Index](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf).

Two details surprised me:

- **The laptop is close to the open frontier.** Meta's full model is 4.3 points behind the best open one, and the compressed version 6.3. Both are much further from the closed ones.
- **The gap depends on the task.** In two programming tests it is about five or six months. In answering factual questions without looking anything up, it is more than two years.

<figure class="fpa-fig">
<svg viewBox="0 0 600 232" role="img" aria-label="How many months the best laptop model trails the frontier, by task: at least 5.0 in programming, 6.4 in terminal work, at least 6.7 in technical reasoning and 28.5 in recalling facts without a connection.">
  <g font-family="system-ui,-apple-system,sans-serif">
    <text x="24" y="30" fill="#e2e8f0" font-size="13">Programming (FrontierCode 2.0)</text><rect x="24" y="38" width="72" height="18" rx="3" fill="#2dd4bf"/><text x="104" y="52" fill="#f8fafc" font-size="13">at least 5.0 months</text>
    <text x="24" y="82" fill="#e2e8f0" font-size="13">Terminal work (Terminal-Bench 4.1)</text><rect x="24" y="90" width="93" height="18" rx="3" fill="#2dd4bf"/><text x="125" y="104" fill="#f8fafc" font-size="13">6.4 months</text>
    <text x="24" y="134" fill="#e2e8f0" font-size="13">Technical reasoning (CritPt v2)</text><rect x="24" y="142" width="97" height="18" rx="3" fill="#2dd4bf"/><text x="129" y="156" fill="#f8fafc" font-size="13">at least 6.7 months</text>
    <text x="24" y="186" fill="#e2e8f0" font-size="13">Recalling facts (SimpleQA Verified)</text><rect x="24" y="194" width="413" height="18" rx="3" fill="#f59e0b"/><text x="445" y="208" fill="#f8fafc" font-size="13">28.5 months</text>
  </g>
</svg>
<figcaption>Months behind the frontier by task, <a href="https://epoch.ai/data-insights/laptop-open-models-eci-gap">as measured by Epoch</a> on 21 December, with the best laptop-sized model for each test. "At least" means that some frontier models have no published score on it.</figcaption>
</figure>

In Epoch's data, bigger models remember more facts, and being newer hardly helps. So if you use a local model, give it search or your own documents instead of trusting its memory.

## What moves the gap

**Competition is no guarantee that the gap will close.** In 2026 OpenAI and Anthropic took turns at the top, and the average gap grew. Competition pushes those behind, and it pushes the leaders too. For the gap to close, the rest have to improve faster, by learning from the leaders or by finding better ways of their own. Four things seem to matter most.

**Computing power.** Epoch estimates that in 2025 Anthropic [spent more than ten times as much on it](https://epoch.ai/gradient-updates/keeping-up-with-the-gpts) as MiniMax and Zhipu, two Chinese labs that release open models, put together. OpenAI's advantage was even bigger.

**Learning from a better model.** Training one model on the answers of another is called distillation. [Anthropic's own test](https://www.anthropic.com/news/distillation-defenses) shows what it can give. A model trained on the full written reasoning of Claude Opus 4.8 solved 80.4% of a set of programming tasks. Trained on summaries of it, 71.8%.

**Chips.** Three of the four best open models come from Chinese companies: Moonshot, Tencent and DeepSeek. Limiting the chips they can get may also limit the open models everyone else can download.

**Who pays, and why.** Big companies don't always mean closed AI. The laptop records of 2026 came from Alibaba, Google, Meta and one start-up, Thinking Machines. They release these models because it suits them, and they can stop.

## Where Anthropic comes in

**Anthropic is running this race and asking for the rules of the race.** I've already written about [how its newest model blocked my own experiment](/en/blog/what-good-is-a-model-you-cant-use). This is the wider picture.

What it already does:

- **It makes its models harder to learn from.** By its own estimate, on its own platform, distillers now take "around 90 to 99%" less data from Claude. It admits that its filters sometimes block legitimate requests, fewer than one in a thousand by its count, and that customers are charged for those too.
- **It keeps some AI research abilities for itself.** [By its own account](https://www.anthropic.com/news/expanding-safeguards-ai-research), since November it has trained its public models so that they improve more slowly at building language models. Opus 5.6 also blocks research on pretraining, the first stage of building one. In Anthropic's apps, an older model takes over. "Our internal research models do not have these limits", it says.

What it asks governments for:

- **[Mandatory safety tests](https://www.anthropic.com/news/position-open-weights-models)** for every "sufficiently capable" model, open or closed.
- **[Power to block](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)** releases and internal training, and an initial wait of "perhaps 60 to 90 days" before a much better model can help build the next one. The wait Anthropic is trying on itself is 14 days.
- **Tougher limits on China's access** to chips, the machines that make them and data centres abroad, and action against large-scale distillation.
- **[An exception to competition law](https://darioamodei.com/post/we-must-pace-the-frontier)**, a narrow one, so that rival AI companies can hold certain conversations about safety.

Anthropic says it has never asked for a ban on open models, and I found nothing that contradicts it. My concern is a different one. A company that rents its model can watch how it is used, correct it and switch it off. A downloaded model can't be called back, as Anthropic itself points out. If regulators give credit for that kind of control, whoever publishes a model starts with a disadvantage it cannot fix.

And control cuts both ways. In June Anthropic weakened some of Claude's answers without telling the users affected. It later made the change visible and called the hidden version "the wrong choice". That can't happen to a copy you have on your own disk.

**If Anthropic gets its way and only the big technology companies can build leading AI, I think the gap will grow.** Fewer companies would decide what gets released, and there would be fewer ways of catching up. I can't prove it, because it hasn't happened. But Anthropic is already [proposing how to measure](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) when the leaders should slow down, building on an idea from OpenAI's chief scientist. Both companies have money riding on where that line goes. Somebody independent should draw it.

## The best arguments against me

**The strongest one is that these rules could shrink the gap.** If only the leaders have to wait, everyone else gains time. Anthropic says it has already delayed its next big training run by at least six weeks, though its smaller research went on. And [its proposal from June](https://www-cdn.anthropic.com/files/4zrzovbb/website/0a58d567024a8b448ff15158ebc3625328dfcc1f.pdf) leaves out many small labs: it covers companies that train very large models and also earn more than 500 million dollars a year from AI or spend more than 1 billion on AI research and development. Its later proposal, the one with the wait, speaks of companies at or near the frontier and gives no figures.

**The second is that the danger isn't invented.** The UK government's AI Security Institute [compared Kimi K3.1 Pro](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges), the best open model, with Claude Mythos 5, released in June. On three simulated networks it was about as good at breaking in, with Claude's safeguards switched off for the test. Anyone has been able to download Kimi since November. Neither passed the hardest test, which newer OpenAI models did.

I accept both, and they don't change my mind. A smaller gap wouldn't make an unfair rule fair. I'd want few rules, and the same ones for everybody. If they treat companies differently, they are unfair. If there are many, even equal ones weigh more on the small companies, which have fewer people and less money to comply with them.

## What to watch in 2027

**These are the signs that would tell me which way it is going:**

- **Whether a laptop model reaches Claude Fable 5,** the best closed model of last June. If the trend holds, Epoch expects it around the middle of the year, between May and November.
- **Whether Meta, Alibaba and Google keep releasing good models,** or only the ones that no longer matter to them.
- **Whether an open model passes a mandatory test** at a cost a small lab can pay, if those tests arrive.
- **Whether the labs' internal models pull away from the ones they sell.** That gap doesn't show in any of my charts.

The gap may keep growing and still matter less to you every year, because more and more of what you do will already be solved. So before paying for the best model, check whether your task needs it. Try an open or a local one on your own work. If it does the job, you can keep a copy, use it without a connection, and the company that released it can't change it or switch it off.

---

*The calculation and the figures are in [the site's repository](https://github.com/JaviMaligno/personal-website/tree/main/scripts/blog/frontier-gaps), with Epoch AI's data (CC BY) as of 21 December 2026. I use Epoch's release dates, which sometimes come before the weights can be downloaded, and its scores for the full models, not the compressed ones. I leave out GPT-Ada, which OpenAI only offers to selected partners and which would make both final gaps 2.6 points larger. I wrote this with Claude, which is made by Anthropic, so I had Codex, OpenAI's agent, research the part about Anthropic separately and review the draft for favouritism.*
