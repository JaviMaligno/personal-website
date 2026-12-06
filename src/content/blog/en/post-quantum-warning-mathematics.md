---
title: "Change the Locks: The Mathematics Behind the Post-Quantum Warning, and What Bitcoin Has to Do"
description: "On 2 December the US government and eight tech companies asked everyone to move to post-quantum cryptography as soon as possible, and Bitcoin fell about 10%. I read the statements and the papers behind them. The worry comes from mathematics: every lock on the internet is a problem nobody has proved hard, and this autumn a machine found a new way into the newest one."
pubDate: 2026-12-04
tags: ["AI", "Mathematics", "Cryptography", "Quantum Computing", "Bitcoin", "Anthropic"]
lang: en
translationKey: post-quantum-warning-mathematics
heroImage: "/blog/post-quantum-warning-mathematics.png"
linkedinImage: "/blog/post-quantum-warning-mathematics-linkedin.png"
linkedinLinks:
  - label: "Anthropic's four lattice papers and Lean proofs"
    url: "https://github.com/anthropics/formal-math/tree/main/lattices"
  - label: "The cryptographers' assessment (CIRG)"
    url: "https://cirg.org/statements/1/"
linkedinSummary: |
  Every lock on the internet is a maths problem nobody has proved hard. We trust it because clever people tried for decades and failed.

  That is the part of this week's post-quantum warning I think is being missed. On 2 December the US government and eight companies (Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle) asked everyone to move to the new post-quantum standards as soon as possible. Bitcoin fell about 10% the next morning.

  Nothing was broken. Two days earlier Anthropic had published a quantum algorithm, found by one of its models, against the lattices behind those same new standards. At the key sizes in use it is hopeless: the reviewers say even 2^1000 operations would fall far short. The paper's own title starts with the word "Galactic".

  So why the hurry? Because the old locks, RSA and elliptic curves, fall to a quantum computer far more cheaply than this. Because traffic recorded today can be decrypted later. And because "people tried and failed" is worth less as evidence when there is a new kind of mathematician trying.

  Bitcoin does not use lattices at all. Its problem is the older one: about 30% of all coins sit behind public keys that are already visible, and fixing that means new address types, signatures roughly 40 times larger, and a decision about the coins whose owners never move them.

  If you run systems: find out where your RSA and elliptic-curve keys are, and how long it would take you to replace them. That number is the one that matters.
---

> **Update, 6 December 2026.** On 5 December OpenAI and Anthropic published a [joint statement](https://www.anthropic.com/news/joint-statement-cryptography): while testing unreleased models, their researchers separately found "weaknesses in some of the cryptography that protects the internet". They do not say which systems, and they are not publishing their methods. They say the weaknesses are in the underlying mathematics and have always been there, that they are unrelated to Anthropic's lattice papers described below, that they do not affect NIST's post-quantum standards, and that they are not an immediate threat. Both companies plan to move their own systems to the new locks in the first half of 2027. This fits the argument of this article rather than changing it: the urgency is about the old locks, and about who is now doing the mathematics. In practice, nothing has been broken.

On Wednesday 2 December three US agencies published a [joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) about cryptography, and within hours eight companies answered with [one of their own](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography), which [OpenAI's post](https://x.com/OpenAI/status/2128337212819357795) alone has been seen four million times: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle asked organisations to move to *post-quantum cryptography*, the encryption designed to survive quantum computers, and to "accelerate the migration as soon as possible". By Thursday morning Bitcoin had lost about a tenth of its value.

Reading the headlines you would think a quantum computer had been switched on somewhere, or that an AI had broken encryption. Neither happened. I read the statements, the four papers that set this off and what the cryptographers who reviewed them wrote, and the story is stranger and, I think, more interesting. The warning comes from a piece of mathematics, produced by a machine, about the *new* locks, the ones everybody is now being told to install faster.

This article explains where the worry comes from, with the mathematics kept in plain words, and then what it means for Bitcoin, which fell hardest and is, oddly, the one system those papers do not touch.

<style>
.pq-fig{background:#1a1a24;border:1px solid rgba(255,255,255,0.1);border-radius:1rem;padding:1.25rem 1.25rem .5rem;margin:2rem 0}
.pq-fig svg{display:block;width:100%;height:auto;font-family:'Inter',-apple-system,system-ui,sans-serif}
.pq-fig figcaption{color:#94a3b8;font-size:.85rem;margin:.9rem .25rem;text-align:center;line-height:1.55}
@media (max-width:640px){.pq-fig{overflow-x:auto;padding:1rem .75rem .25rem}.pq-fig svg{min-width:540px}}
</style>

## What was actually said

**Four things happened in seventeen days, and only the last two made the news.**

<figure class="pq-fig">
<svg viewBox="0 0 600 130" role="img" aria-label="Timeline of seventeen days: on 16 November Anthropic shares its lattice results with cryptographers; on 30 November it publishes four papers and the reviewers publish their assessment; on 2 December three US agencies and eight companies ask for a faster move to post-quantum cryptography; on 3 December Bitcoin falls about 10 percent.">
<line x1="70" y1="60" x2="535" y2="60" stroke="#64748b" stroke-width="2"/>
<circle cx="70" cy="60" r="7" fill="#2dd4bf"/>
<text x="70" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#5eead4">16 Nov</text>
<text x="70" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Results shared</text>
<text x="70" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">with cryptographers</text>
<circle cx="205" cy="60" r="7" fill="#2dd4bf"/>
<text x="205" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#5eead4">30 Nov</text>
<text x="205" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Four papers published</text>
<text x="205" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">reviewers: “galactic”</text>
<circle cx="375" cy="60" r="7" fill="#f59e0b"/>
<text x="375" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#fbbf24">2 Dec</text>
<text x="375" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Government and 8 companies</text>
<text x="375" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">ask to migrate faster</text>
<circle cx="535" cy="60" r="7" fill="#f59e0b"/>
<text x="535" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#fbbf24">3 Dec</text>
<text x="535" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Bitcoin falls</text>
<text x="535" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">about 10%</text>
</svg>
<figcaption>The mathematics was public for two days before the statements. The market reacted to the statements.</figcaption>
</figure>

On 16 November Anthropic privately showed a group of cryptographers a set of results about *lattices*, the mathematics underneath the new encryption standards. On 30 November it [published them](https://github.com/anthropics/formal-math/tree/main/lattices): four papers, with their proofs checked by computer in [Lean](https://lean-lang.org/), a language for writing proofs a machine can verify. The repository says the results "were discovered by an internal research Claude model". The same day the cryptographers, writing as the Cryptography Incident Review Group (CIRG), published [their assessment](https://cirg.org/statements/1/).

Two days later came the government statement, signed by the Office of the National Cyber Director, the National Security Agency and the Cybersecurity and Infrastructure Security Agency. It is short and names no company and no paper. It says that frontier AI models have "demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics", that AI companies "have disclosed discoveries that impact the security of some cryptography currently in use", and that these advances "do not present an immediate and widespread threat to that cryptography". Then it asks industry and government to upgrade "expeditiously".

The companies' statement is two sentences long. This is all of it, as OpenAI posted it:

![OpenAI's post on X with the joint statement of Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle on the transition to post-quantum cryptography, 3 December 2026](/blog/post-quantum-warning-mathematics-openai-post.jpg)

Notice what the stated reason is. The word "quantum" appears once, in the name of the transition the government was already running. The reason given for hurrying is that machines are now doing mathematics.

## Every lock is a maths problem nobody has solved

**The encryption that protects a bank transfer or a chat message rests on a problem that is easy in one direction and, as far as anyone knows, hopeless in the other.**

The classic example is multiplication. Give me two prime numbers of 300 digits each and I multiply them in a blink. Give me the 600-digit product and ask for the two primes, and the best method known would take longer than the age of the universe. That gap is [RSA](https://en.wikipedia.org/wiki/RSA_cryptosystem), from 1977: the product is the public key, the primes are the private one.

The other workhorse is the [elliptic curve](https://en.wikipedia.org/wiki/Elliptic-curve_cryptography). There the easy direction is "start at a point on a curve and take a secret number of steps", and the hard one is "here are the start and the end: how many steps?". It does the same job as RSA with much smaller keys, which is why it secures most web connections and every Bitcoin transaction.

<figure class="pq-fig">
<svg viewBox="0 0 600 274" role="img" aria-label="Two one-way streets. Left, RSA: multiplying the primes 61 and 53 gives 3233 in one step, while recovering the two primes from 3233 means searching; with primes of 300 digits the search would outlast the universe. Right, an elliptic curve: starting at a point G and hopping along the curve a secret number of times is quick, while working out the number of hops from the start and end points is the hard direction.">
<text x="145" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#e2e8f0">RSA: multiply</text>
<rect x="40" y="52" width="60" height="38" rx="6" fill="#23232f" stroke="#2dd4bf"/><text x="70" y="77" text-anchor="middle" font-size="16" font-weight="700" fill="#5eead4">61</text>
<rect x="125" y="52" width="60" height="38" rx="6" fill="#23232f" stroke="#2dd4bf"/><text x="155" y="77" text-anchor="middle" font-size="16" font-weight="700" fill="#5eead4">53</text>
<text x="112" y="77" text-anchor="middle" font-size="16" fill="#94a3b8">×</text>
<rect x="85" y="150" width="120" height="40" rx="6" fill="#23232f" stroke="#f59e0b"/><text x="145" y="176" text-anchor="middle" font-size="17" font-weight="700" fill="#fbbf24">3233</text>
<line x1="105" y1="96" x2="105" y2="140" stroke="#2dd4bf" stroke-width="2.5"/><path d="M105 146 l-6 -11 h12 z" fill="#2dd4bf"/>
<line x1="185" y1="144" x2="185" y2="102" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M185 96 l-6 11 h12 z" fill="#f59e0b"/>
<text x="97" y="122" text-anchor="end" font-size="10.5" fill="#5eead4">easy</text>
<text x="195" y="122" font-size="10.5" fill="#fbbf24">hard</text>
<text x="145" y="212" text-anchor="middle" font-size="11" fill="#5eead4">easy: one multiplication</text>
<text x="145" y="228" text-anchor="middle" font-size="11" fill="#fbbf24">hard: which two primes?</text>
<text x="145" y="250" text-anchor="middle" font-size="10.5" fill="#94a3b8">with 300-digit primes,</text>
<text x="145" y="264" text-anchor="middle" font-size="10.5" fill="#94a3b8">longer than the age of the universe</text>
<line x1="300" y1="40" x2="300" y2="262" stroke="rgba(255,255,255,0.1)"/>
<text x="455" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#e2e8f0">Elliptic curve: hop</text>
<path d="M573.0 209.4 L571.9 208.6 L570.8 207.7 L569.6 206.9 L568.5 206.1 L567.4 205.3 L566.3 204.5 L565.1 203.6 L564.0 202.8 L562.9 202.0 L561.8 201.2 L560.6 200.4 L559.5 199.7 L558.4 198.9 L557.3 198.1 L556.1 197.3 L555.0 196.6 L553.9 195.8 L552.8 195.0 L551.6 194.3 L550.5 193.5 L549.4 192.8 L548.3 192.0 L547.1 191.3 L546.0 190.5 L544.9 189.8 L543.8 189.1 L542.6 188.4 L541.5 187.6 L540.4 186.9 L539.3 186.2 L538.1 185.5 L537.0 184.8 L535.9 184.1 L534.8 183.4 L533.6 182.8 L532.5 182.1 L531.4 181.4 L530.3 180.8 L529.1 180.1 L528.0 179.4 L526.9 178.8 L525.8 178.1 L524.6 177.5 L523.5 176.9 L522.4 176.2 L521.3 175.6 L520.1 175.0 L519.0 174.4 L517.9 173.8 L516.8 173.2 L515.6 172.6 L514.5 172.0 L513.4 171.4 L512.3 170.9 L511.1 170.3 L510.0 169.7 L508.9 169.2 L507.8 168.6 L506.6 168.1 L505.5 167.6 L504.4 167.0 L503.3 166.5 L502.1 166.0 L501.0 165.5 L499.9 165.0 L498.8 164.5 L497.6 164.0 L496.5 163.6 L495.4 163.1 L494.3 162.6 L493.1 162.2 L492.0 161.7 L490.9 161.3 L489.8 160.9 L488.6 160.5 L487.5 160.0 L486.4 159.6 L485.3 159.2 L484.1 158.9 L483.0 158.5 L481.9 158.1 L480.8 157.8 L479.6 157.4 L478.5 157.1 L477.4 156.7 L476.3 156.4 L475.1 156.1 L474.0 155.8 L472.9 155.5 L471.8 155.2 L470.6 154.9 L469.5 154.6 L468.4 154.4 L467.3 154.1 L466.1 153.9 L465.0 153.7 L463.9 153.4 L462.8 153.2 L461.6 153.0 L460.5 152.8 L459.4 152.6 L458.3 152.4 L457.1 152.3 L456.0 152.1 L454.9 152.0 L453.8 151.8 L452.6 151.7 L451.5 151.5 L450.4 151.4 L449.3 151.3 L448.1 151.2 L447.0 151.1 L445.9 151.0 L444.8 150.9 L443.6 150.8 L442.5 150.8 L441.4 150.7 L440.3 150.6 L439.1 150.6 L438.0 150.5 L436.9 150.5 L435.8 150.4 L434.6 150.4 L433.5 150.4 L432.4 150.3 L431.3 150.3 L430.1 150.3 L429.0 150.3 L427.9 150.3 L426.8 150.3 L425.6 150.2 L424.5 150.2 L423.4 150.2 L422.3 150.2 L421.1 150.2 L420.0 150.2 L418.9 150.2 L417.8 150.2 L416.6 150.2 L415.5 150.2 L414.4 150.2 L413.3 150.2 L412.1 150.2 L411.0 150.2 L409.9 150.2 L408.8 150.2 L407.6 150.2 L406.5 150.2 L405.4 150.2 L404.3 150.1 L403.1 150.1 L402.0 150.1 L400.9 150.1 L399.8 150.0 L398.6 150.0 L397.5 150.0 L396.4 149.9 L395.3 149.8 L394.1 149.8 L393.0 149.7 L391.9 149.6 L390.8 149.6 L389.6 149.5 L388.5 149.4 L387.4 149.3 L386.3 149.2 L385.1 149.0 L384.0 148.9 L382.9 148.8 L381.8 148.6 L380.6 148.5 L379.5 148.3 L378.4 148.1 L377.3 147.9 L376.1 147.7 L375.0 147.5 L373.9 147.2 L372.8 147.0 L371.6 146.7 L370.5 146.4 L369.4 146.1 L368.3 145.8 L367.1 145.4 L366.0 145.0 L364.9 144.6 L363.8 144.2 L362.6 143.8 L361.5 143.3 L360.4 142.8 L359.3 142.2 L358.1 141.6 L357.0 141.0 L355.9 140.3 L354.8 139.5 L353.6 138.7 L352.5 137.8 L351.4 136.8 L350.3 135.6 L349.1 134.3 L348.0 132.6 L346.9 130.4 L345.8 125.0 L345.8 125.0 L346.9 119.6 L348.0 117.4 L349.1 115.7 L350.3 114.4 L351.4 113.2 L352.5 112.2 L353.6 111.3 L354.8 110.5 L355.9 109.7 L357.0 109.0 L358.1 108.4 L359.3 107.8 L360.4 107.2 L361.5 106.7 L362.6 106.2 L363.8 105.8 L364.9 105.4 L366.0 105.0 L367.1 104.6 L368.3 104.2 L369.4 103.9 L370.5 103.6 L371.6 103.3 L372.8 103.0 L373.9 102.8 L375.0 102.5 L376.1 102.3 L377.3 102.1 L378.4 101.9 L379.5 101.7 L380.6 101.5 L381.8 101.4 L382.9 101.2 L384.0 101.1 L385.1 101.0 L386.3 100.8 L387.4 100.7 L388.5 100.6 L389.6 100.5 L390.8 100.4 L391.9 100.4 L393.0 100.3 L394.1 100.2 L395.3 100.2 L396.4 100.1 L397.5 100.0 L398.6 100.0 L399.8 100.0 L400.9 99.9 L402.0 99.9 L403.1 99.9 L404.3 99.9 L405.4 99.8 L406.5 99.8 L407.6 99.8 L408.8 99.8 L409.9 99.8 L411.0 99.8 L412.1 99.8 L413.3 99.8 L414.4 99.8 L415.5 99.8 L416.6 99.8 L417.8 99.8 L418.9 99.8 L420.0 99.8 L421.1 99.8 L422.3 99.8 L423.4 99.8 L424.5 99.8 L425.6 99.8 L426.8 99.7 L427.9 99.7 L429.0 99.7 L430.1 99.7 L431.3 99.7 L432.4 99.7 L433.5 99.6 L434.6 99.6 L435.8 99.6 L436.9 99.5 L438.0 99.5 L439.1 99.4 L440.3 99.4 L441.4 99.3 L442.5 99.2 L443.6 99.2 L444.8 99.1 L445.9 99.0 L447.0 98.9 L448.1 98.8 L449.3 98.7 L450.4 98.6 L451.5 98.5 L452.6 98.3 L453.8 98.2 L454.9 98.0 L456.0 97.9 L457.1 97.7 L458.3 97.6 L459.4 97.4 L460.5 97.2 L461.6 97.0 L462.8 96.8 L463.9 96.6 L465.0 96.3 L466.1 96.1 L467.3 95.9 L468.4 95.6 L469.5 95.4 L470.6 95.1 L471.8 94.8 L472.9 94.5 L474.0 94.2 L475.1 93.9 L476.3 93.6 L477.4 93.3 L478.5 92.9 L479.6 92.6 L480.8 92.2 L481.9 91.9 L483.0 91.5 L484.1 91.1 L485.3 90.8 L486.4 90.4 L487.5 90.0 L488.6 89.5 L489.8 89.1 L490.9 88.7 L492.0 88.3 L493.1 87.8 L494.3 87.4 L495.4 86.9 L496.5 86.4 L497.6 86.0 L498.8 85.5 L499.9 85.0 L501.0 84.5 L502.1 84.0 L503.3 83.5 L504.4 83.0 L505.5 82.4 L506.6 81.9 L507.8 81.4 L508.9 80.8 L510.0 80.3 L511.1 79.7 L512.3 79.1 L513.4 78.6 L514.5 78.0 L515.6 77.4 L516.8 76.8 L517.9 76.2 L519.0 75.6 L520.1 75.0 L521.3 74.4 L522.4 73.8 L523.5 73.1 L524.6 72.5 L525.8 71.9 L526.9 71.2 L528.0 70.6 L529.1 69.9 L530.3 69.2 L531.4 68.6 L532.5 67.9 L533.6 67.2 L534.8 66.6 L535.9 65.9 L537.0 65.2 L538.1 64.5 L539.3 63.8 L540.4 63.1 L541.5 62.4 L542.6 61.6 L543.8 60.9 L544.9 60.2 L546.0 59.5 L547.1 58.7 L548.3 58.0 L549.4 57.2 L550.5 56.5 L551.6 55.7 L552.8 55.0 L553.9 54.2 L555.0 53.4 L556.1 52.7 L557.3 51.9 L558.4 51.1 L559.5 50.3 L560.6 49.6 L561.8 48.8 L562.9 48.0 L564.0 47.2 L565.1 46.4 L566.3 45.5 L567.4 44.7 L568.5 43.9 L569.6 43.1 L570.8 42.3 L571.9 41.4 L573.0 40.6" fill="none" stroke="#64748b" stroke-width="2"/>
<line x1="357.5" y1="108.8" x2="420.3" y2="99.8" stroke="#2dd4bf" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.8"/>
<line x1="420.3" y1="99.8" x2="486.6" y2="159.7" stroke="#2dd4bf" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.8"/>
<line x1="486.6" y1="159.7" x2="498.8" y2="85.5" stroke="#2dd4bf" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.8"/>
<line x1="498.8" y1="85.5" x2="411.9" y2="150.2" stroke="#2dd4bf" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.8"/>
<circle cx="357.5" cy="108.8" r="5" fill="#2dd4bf"/>
<text x="365.5" y="101.8" font-size="11.5" font-weight="700" fill="#5eead4" stroke="#1a1a24" stroke-width="3.5" paint-order="stroke">G</text>
<circle cx="420.3" cy="99.8" r="5" fill="#2dd4bf"/>
<text x="428.3" y="92.8" font-size="11.5" font-weight="700" fill="#5eead4" stroke="#1a1a24" stroke-width="3.5" paint-order="stroke"></text>
<circle cx="486.6" cy="159.7" r="5" fill="#2dd4bf"/>
<text x="494.6" y="152.7" font-size="11.5" font-weight="700" fill="#5eead4" stroke="#1a1a24" stroke-width="3.5" paint-order="stroke"></text>
<circle cx="498.8" cy="85.5" r="5" fill="#2dd4bf"/>
<text x="506.8" y="78.5" font-size="11.5" font-weight="700" fill="#5eead4" stroke="#1a1a24" stroke-width="3.5" paint-order="stroke"></text>
<circle cx="411.9" cy="150.2" r="5" fill="#f59e0b"/>
<text x="419.9" y="143.2" font-size="11.5" font-weight="700" fill="#fbbf24" stroke="#1a1a24" stroke-width="3.5" paint-order="stroke">kG</text>
<text x="455" y="234" text-anchor="middle" font-size="11" fill="#5eead4">easy: start at G, take k hops</text>
<text x="455" y="250" text-anchor="middle" font-size="11" fill="#fbbf24">hard: given G and the end, find k</text>
</svg>
<figcaption>The two locks in everyday use. Each is a calculation that is quick forwards and, as far as anyone knows, hopeless backwards. The curve drawn is the shape of Bitcoin's, y² = x³ + 7; the real one lives on whole numbers and looks like scattered dots.</figcaption>
</figure>

The uncomfortable part is in the phrase "as far as anyone knows". **Nobody has proved that factoring is hard**, or that counting steps on a curve is. A proof would settle [P versus NP](https://en.wikipedia.org/wiki/P_versus_NP_problem), the most famous open question in computer science, and we are nowhere near. What we have is evidence of a particular kind: very good people have attacked these problems for decades and failed.

That kind of evidence can evaporate. In October I wrote about [the exponential time hypothesis](/en/blog/exponential-time-hypothesis-falls), a 27-year-old assumption that hundreds of results were built on, and which fell twice in one day to algorithms found with AI. Cryptography lives on assumptions of exactly that sort.

## The first crack: a quantum computer, in 1994

**For RSA and elliptic curves the bad news is thirty years old.** In 1994 Peter Shor found [an algorithm](https://en.wikipedia.org/wiki/Shor%27s_algorithm) that solves both problems quickly on a [quantum computer](https://en.wikipedia.org/wiki/Quantum_computing).

The idea can be said in a paragraph. Take a number $a$ and look at its powers, $a, a^2, a^3, \dots$, keeping only the remainder after dividing by the number $N$ you want to factor. The remainders eventually repeat, in a cycle. The length of that cycle gives away the factors of $N$. Finding the length by ordinary computation is as hard as factoring. A quantum computer can put all the powers in superposition at once and make them interfere so that the cycle length is what survives, the way a prism separates a note from noise. Counting steps on an elliptic curve hides a cycle of the same kind, so the same algorithm breaks it.

The smallest example shows the whole mechanism. To factor 15, take the powers of 7: their remainders run 1, 7, 4, 13 and then start again.

<figure class="pq-fig">
<svg viewBox="0 0 600 288" role="img" aria-label="How Shor's algorithm finds a cycle. Top: the remainders of the powers of 7 divided by 15 are 1, 7, 4, 13 and then repeat, a cycle of length 4. Bottom: after quantum interference, the only outcomes with any probability are the evenly spaced ones, 0, 4, 8 and 12 out of 16, and that spacing reveals the cycle length.">
<text x="300" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#e2e8f0">powers of 7, remainder after dividing by 15</text>
<rect x="56" y="106.8" width="20" height="5.2" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="66" y="102.8" text-anchor="middle" font-size="10" fill="#e2e8f0">1</text>
<text x="66" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">0</text>
<rect x="85" y="75.6" width="20" height="36.4" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="95" y="71.6" text-anchor="middle" font-size="10" fill="#e2e8f0">7</text>
<text x="95" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">1</text>
<rect x="114" y="91.2" width="20" height="20.8" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="124" y="87.2" text-anchor="middle" font-size="10" fill="#e2e8f0">4</text>
<text x="124" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">2</text>
<rect x="143" y="44.4" width="20" height="67.6" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="153" y="40.4" text-anchor="middle" font-size="10" fill="#e2e8f0">13</text>
<text x="153" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">3</text>
<rect x="172" y="106.8" width="20" height="5.2" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="182" y="102.8" text-anchor="middle" font-size="10" fill="#e2e8f0">1</text>
<text x="182" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">4</text>
<rect x="201" y="75.6" width="20" height="36.4" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="211" y="71.6" text-anchor="middle" font-size="10" fill="#e2e8f0">7</text>
<text x="211" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">5</text>
<rect x="230" y="91.2" width="20" height="20.8" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="240" y="87.2" text-anchor="middle" font-size="10" fill="#e2e8f0">4</text>
<text x="240" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">6</text>
<rect x="259" y="44.4" width="20" height="67.6" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="269" y="40.4" text-anchor="middle" font-size="10" fill="#e2e8f0">13</text>
<text x="269" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">7</text>
<rect x="288" y="106.8" width="20" height="5.2" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="298" y="102.8" text-anchor="middle" font-size="10" fill="#e2e8f0">1</text>
<text x="298" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">8</text>
<rect x="317" y="75.6" width="20" height="36.4" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="327" y="71.6" text-anchor="middle" font-size="10" fill="#e2e8f0">7</text>
<text x="327" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">9</text>
<rect x="346" y="91.2" width="20" height="20.8" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="356" y="87.2" text-anchor="middle" font-size="10" fill="#e2e8f0">4</text>
<text x="356" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">10</text>
<rect x="375" y="44.4" width="20" height="67.6" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="385" y="40.4" text-anchor="middle" font-size="10" fill="#e2e8f0">13</text>
<text x="385" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">11</text>
<rect x="404" y="106.8" width="20" height="5.2" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="414" y="102.8" text-anchor="middle" font-size="10" fill="#e2e8f0">1</text>
<text x="414" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">12</text>
<rect x="433" y="75.6" width="20" height="36.4" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="443" y="71.6" text-anchor="middle" font-size="10" fill="#e2e8f0">7</text>
<text x="443" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">13</text>
<rect x="462" y="91.2" width="20" height="20.8" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="472" y="87.2" text-anchor="middle" font-size="10" fill="#e2e8f0">4</text>
<text x="472" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">14</text>
<rect x="491" y="44.4" width="20" height="67.6" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="501" y="40.4" text-anchor="middle" font-size="10" fill="#e2e8f0">13</text>
<text x="501" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">15</text>
<path d="M56 136 v6 h105 v-6" fill="none" stroke="#fbbf24" stroke-width="1.2"/>
<text x="108.5" y="156" text-anchor="middle" font-size="11" fill="#fbbf24">cycle of length 4</text>
<text x="524" y="126" font-size="9.5" fill="#64748b">exponent</text>
<text x="300" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="#e2e8f0">what the quantum computer measures after interference</text>
<line x1="50" y1="262" x2="520" y2="262" stroke="#64748b"/>
<rect x="60" y="214" width="12" height="48" rx="2" fill="#f59e0b"/>
<text x="66" y="276" text-anchor="middle" font-size="9.5" fill="#fbbf24">0</text>
<rect x="89" y="260" width="12" height="2" fill="#64748b"/>
<text x="95" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">1</text>
<rect x="118" y="260" width="12" height="2" fill="#64748b"/>
<text x="124" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">2</text>
<rect x="147" y="260" width="12" height="2" fill="#64748b"/>
<text x="153" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">3</text>
<rect x="176" y="214" width="12" height="48" rx="2" fill="#f59e0b"/>
<text x="182" y="276" text-anchor="middle" font-size="9.5" fill="#fbbf24">4</text>
<rect x="205" y="260" width="12" height="2" fill="#64748b"/>
<text x="211" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">5</text>
<rect x="234" y="260" width="12" height="2" fill="#64748b"/>
<text x="240" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">6</text>
<rect x="263" y="260" width="12" height="2" fill="#64748b"/>
<text x="269" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">7</text>
<rect x="292" y="214" width="12" height="48" rx="2" fill="#f59e0b"/>
<text x="298" y="276" text-anchor="middle" font-size="9.5" fill="#fbbf24">8</text>
<rect x="321" y="260" width="12" height="2" fill="#64748b"/>
<text x="327" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">9</text>
<rect x="350" y="260" width="12" height="2" fill="#64748b"/>
<text x="356" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">10</text>
<rect x="379" y="260" width="12" height="2" fill="#64748b"/>
<text x="385" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">11</text>
<rect x="408" y="214" width="12" height="48" rx="2" fill="#f59e0b"/>
<text x="414" y="276" text-anchor="middle" font-size="9.5" fill="#fbbf24">12</text>
<rect x="437" y="260" width="12" height="2" fill="#64748b"/>
<text x="443" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">13</text>
<rect x="466" y="260" width="12" height="2" fill="#64748b"/>
<text x="472" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">14</text>
<rect x="495" y="260" width="12" height="2" fill="#64748b"/>
<text x="501" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">15</text>
<path d="M66 204 h116" fill="none" stroke="#fbbf24" stroke-width="1.2"/><path d="M66 200 v8 M182 200 v8" stroke="#fbbf24" stroke-width="1.2"/>
<text x="192" y="208" font-size="11" fill="#fbbf24">the spacing gives the cycle</text>
<text x="524" y="276" font-size="9.5" fill="#64748b">outcome</text>
</svg>
<figcaption>Factoring 15 the quantum way. The remainders repeat every 4 steps; interference cancels every outcome except the evenly spaced ones, and their spacing gives away the 4. Then 7² − 1 = 48 and 7² + 1 = 50 share the factors 3 and 5 with 15.</figcaption>
</figure>

No machine that anyone has shown can run Shor's algorithm at the sizes that matter. But a secret does not have to be read today to be lost: an adversary can record encrypted traffic now and decrypt it when the machine exists. Cryptographers call it [harvest now, decrypt later](https://en.wikipedia.org/wiki/Harvest_now,_decrypt_later).

So in 2016 the US standards body, NIST, opened a competition for replacements, and in August 2024 it published three: [ML-KEM](https://csrc.nist.gov/pubs/fips/203/final) for agreeing on keys, and [ML-DSA](https://csrc.nist.gov/pubs/fips/204/final) and [SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final) for signatures. The first two rest on lattices.

## The new locks: a secret hidden under noise

**The lattice problem is school algebra with a little dirt thrown in.** Suppose I pick two secret numbers and give you three equations about them, working with remainders modulo 17:

$$2s_1 + 7s_2 = 7 \qquad 5s_1 + s_2 = 3 \qquad 4s_1 + 9s_2 = 6 \pmod{17}$$

You solve this as you did at fifteen and find $s_1 = 3$, $s_2 = 5$. Now I add a small error to each right-hand side, $+1$, $-1$ or $0$, and give you $8$, $2$ and $6$ instead. Nothing fits exactly any more. You have to find the secret that *almost* fits. With two unknowns you can try everything. With several hundred, every method known takes a time that grows exponentially.

This is [learning with errors](https://en.wikipedia.org/wiki/Learning_with_errors), introduced by Oded Regev in 2005. The geometric picture explains the name "lattice": the exact solutions form a regular grid of points in a space with hundreds of dimensions, the noisy data is a point slightly off the grid, and the task is to find the grid point nearest to it.

<figure class="pq-fig">
<svg viewBox="0 0 600 250" role="img" aria-label="A lattice in two dimensions: a regular grid of points, and a target point slightly off the grid. In two dimensions the nearest grid point is obvious at a glance. ML-KEM-768 hides its secret the same way in 768 dimensions, where every known method takes exponential time.">
<circle cx="24" cy="106" r="3.2" fill="#64748b"/>
<circle cx="34" cy="136" r="3.2" fill="#64748b"/>
<circle cx="44" cy="166" r="3.2" fill="#64748b"/>
<circle cx="54" cy="196" r="3.2" fill="#64748b"/>
<circle cx="38" cy="52" r="3.2" fill="#64748b"/>
<circle cx="48" cy="82" r="3.2" fill="#64748b"/>
<circle cx="58" cy="112" r="3.2" fill="#64748b"/>
<circle cx="68" cy="142" r="3.2" fill="#64748b"/>
<circle cx="78" cy="172" r="3.2" fill="#64748b"/>
<circle cx="88" cy="202" r="3.2" fill="#64748b"/>
<circle cx="72" cy="58" r="3.2" fill="#64748b"/>
<circle cx="82" cy="88" r="3.2" fill="#64748b"/>
<circle cx="92" cy="118" r="3.2" fill="#64748b"/>
<circle cx="102" cy="148" r="3.2" fill="#64748b"/>
<circle cx="112" cy="178" r="3.2" fill="#64748b"/>
<circle cx="122" cy="208" r="3.2" fill="#64748b"/>
<circle cx="106" cy="64" r="3.2" fill="#64748b"/>
<circle cx="116" cy="94" r="3.2" fill="#64748b"/>
<circle cx="126" cy="124" r="3.2" fill="#64748b"/>
<circle cx="136" cy="154" r="3.2" fill="#64748b"/>
<circle cx="146" cy="184" r="3.2" fill="#64748b"/>
<circle cx="156" cy="214" r="3.2" fill="#64748b"/>
<circle cx="140" cy="70" r="3.2" fill="#64748b"/>
<circle cx="150" cy="100" r="3.2" fill="#64748b"/>
<circle cx="160" cy="130" r="3.2" fill="#64748b"/>
<circle cx="170" cy="160" r="5" fill="#2dd4bf"/>
<circle cx="180" cy="190" r="3.2" fill="#64748b"/>
<circle cx="174" cy="76" r="3.2" fill="#64748b"/>
<circle cx="184" cy="106" r="3.2" fill="#64748b"/>
<circle cx="194" cy="136" r="3.2" fill="#64748b"/>
<circle cx="204" cy="166" r="3.2" fill="#64748b"/>
<circle cx="214" cy="196" r="3.2" fill="#64748b"/>
<circle cx="208" cy="82" r="3.2" fill="#64748b"/>
<circle cx="218" cy="112" r="3.2" fill="#64748b"/>
<circle cx="228" cy="142" r="3.2" fill="#64748b"/>
<circle cx="238" cy="172" r="3.2" fill="#64748b"/>
<circle cx="248" cy="202" r="3.2" fill="#64748b"/>
<circle cx="242" cy="88" r="3.2" fill="#64748b"/>
<circle cx="252" cy="118" r="3.2" fill="#64748b"/>
<circle cx="262" cy="148" r="3.2" fill="#64748b"/>
<circle cx="272" cy="178" r="3.2" fill="#64748b"/>
<circle cx="282" cy="208" r="3.2" fill="#64748b"/>
<circle cx="276" cy="94" r="3.2" fill="#64748b"/>
<circle cx="286" cy="124" r="3.2" fill="#64748b"/>
<line x1="180" y1="151" x2="170" y2="160" stroke="#fbbf24" stroke-width="1.5" stroke-dasharray="3 2"/>
<circle cx="180" cy="151" r="4.5" fill="#f59e0b"/>
<text x="189" y="145" font-size="11.5" fill="#fbbf24" stroke="#1a1a24" stroke-width="4" paint-order="stroke">noisy data</text>
<text x="160" y="179" text-anchor="end" font-size="11.5" fill="#5eead4" stroke="#1a1a24" stroke-width="4" paint-order="stroke">the secret</text>
<text x="157" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#e2e8f0">2 dimensions</text>
<text x="157" y="238" text-anchor="middle" font-size="12" fill="#94a3b8">you see the nearest point</text>
<line x1="315" y1="40" x2="315" y2="220" stroke="rgba(255,255,255,0.1)" stroke-width="1"/>
<text x="455" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#e2e8f0">ML-KEM-768</text>
<text x="455" y="104" text-anchor="middle" font-size="30" font-weight="700" fill="#fbbf24">768 dimensions</text>
<text x="455" y="142" text-anchor="middle" font-size="12.5" fill="#94a3b8">same question:</text>
<text x="455" y="162" text-anchor="middle" font-size="12.5" fill="#e2e8f0">which grid point is nearest?</text>
<text x="455" y="238" text-anchor="middle" font-size="12" fill="#94a3b8">best known methods: exponential time</text>
</svg>
<figcaption>Learning with errors as geometry. The exact solutions form a grid; the data you are given is a point just off it.</figcaption>
</figure>

Used raw, these systems need keys of hundreds of kilobytes. So the standards add structure. In place of plain numbers, each unknown is a polynomial with 256 coefficients, and the arithmetic wraps around so that $x^{256} = -1$. A handful of such polynomials replaces a huge table of numbers, and a public key shrinks to about one kilobyte ([1,184 bytes](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) for ML-KEM-768). These are *structured* or *module* lattices, and they have two dials: the degree $n$ of the polynomials, fixed at 256, and the number $k$ of polynomials, called the rank, which is 2, 3 or 4 depending on the security level.

Structure is symmetry, and symmetry is what an attacker looks for. That has always been the known price of the small keys.

## What the machine found

**The first of the four papers, [*Galactic quasi-polynomial quantum algorithms for integral and module lattices*](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf), gives a quantum algorithm that exploits exactly that symmetry.** It runs to 283 pages. For module lattices of small rank it solves the standard hard problems, including the version of learning with errors used in the standards, in *quasi-polynomial* time: in the reviewers' words, about $n^{\mathrm{poly}(k)\cdot\log n}$ steps. Before this, the cost of every known attack grew exponentially with $n$. Like Shor's, it works by hunting for a hidden symmetry with quantum interference.

That sounds like the end of lattice cryptography. It is not, and the reason is the two dials.

<figure class="pq-fig">
<svg viewBox="0 0 600 305" role="img" aria-label="The two dials of the lattice standards. Horizontally, the polynomial degree n: 256, 512, 1024, 2048. Vertically, the rank k: 2, 3, 4. The three ML-KEM parameter sets sit in a column at n equals 256 and differ only in rank. The new quantum attack gets cheap as n grows and its cost explodes as k grows, so it misses the direction in which the standards are strengthened.">
<line x1="95" y1="250" x2="560" y2="250" stroke="#64748b" stroke-width="1.5"/>
<line x1="95" y1="250" x2="95" y2="60" stroke="#64748b" stroke-width="1.5"/>
<line x1="150" y1="250" x2="150" y2="255" stroke="#64748b"/>
<text x="150" y="271" text-anchor="middle" font-size="12" fill="#94a3b8">256</text>
<line x1="265" y1="250" x2="265" y2="255" stroke="#64748b"/>
<text x="265" y="271" text-anchor="middle" font-size="12" fill="#94a3b8">512</text>
<line x1="380" y1="250" x2="380" y2="255" stroke="#64748b"/>
<text x="380" y="271" text-anchor="middle" font-size="12" fill="#94a3b8">1024</text>
<line x1="495" y1="250" x2="495" y2="255" stroke="#64748b"/>
<text x="495" y="271" text-anchor="middle" font-size="12" fill="#94a3b8">2048</text>
<line x1="90" y1="215" x2="95" y2="215" stroke="#64748b"/>
<text x="80" y="219" text-anchor="end" font-size="12" fill="#94a3b8">2</text>
<line x1="90" y1="160" x2="95" y2="160" stroke="#64748b"/>
<text x="80" y="164" text-anchor="end" font-size="12" fill="#94a3b8">3</text>
<line x1="90" y1="105" x2="95" y2="105" stroke="#64748b"/>
<text x="80" y="109" text-anchor="end" font-size="12" fill="#94a3b8">4</text>
<text x="328" y="292" text-anchor="middle" font-size="12.5" fill="#e2e8f0">polynomial degree n</text>
<text x="34" y="160" text-anchor="middle" font-size="12.5" fill="#e2e8f0" transform="rotate(-90 34 160)">rank k</text>
<rect x="126" y="84" width="48" height="152" rx="8" fill="rgba(45,212,191,0.08)" stroke="rgba(45,212,191,0.45)" stroke-dasharray="4 3"/>
<circle cx="150" cy="215" r="6" fill="#2dd4bf"/>
<text x="184" y="219" font-size="11.5" fill="#5eead4" font-family="ui-monospace,'JetBrains Mono',monospace">ML-KEM-512</text>
<circle cx="150" cy="160" r="6" fill="#2dd4bf"/>
<text x="184" y="164" font-size="11.5" fill="#5eead4" font-family="ui-monospace,'JetBrains Mono',monospace">ML-KEM-768</text>
<circle cx="150" cy="105" r="6" fill="#2dd4bf"/>
<text x="184" y="109" font-size="11.5" fill="#5eead4" font-family="ui-monospace,'JetBrains Mono',monospace">ML-KEM-1024</text>
<text x="150" y="60" text-anchor="middle" font-size="11.5" fill="#5eead4">the standards fix n = 256</text>
<text x="150" y="75" text-anchor="middle" font-size="11.5" fill="#5eead4">and only move up</text>
<line x1="300" y1="215" x2="525" y2="215" stroke="#f59e0b" stroke-width="2.5"/><path d="M525 215 l-11 -6 v12 z" fill="#f59e0b"/>
<text x="412" y="198" text-anchor="middle" font-size="11.5" fill="#fbbf24">new attack: cost grows slowly this way</text>
<text x="412" y="236" text-anchor="middle" font-size="11" fill="#94a3b8">(quasi-polynomial in n)</text>
<line x1="330" y1="170" x2="330" y2="78" stroke="#f59e0b" stroke-width="2.5"/><path d="M330 78 l-6 11 h12 z" fill="#f59e0b"/>
<text x="344" y="104" font-size="11.5" fill="#fbbf24">and explodes</text>
<text x="344" y="120" font-size="11.5" fill="#fbbf24">this way</text>
<text x="344" y="138" font-size="11" fill="#94a3b8">(k⁸ in the exponent)</text>
</svg>
<figcaption>The attack is fast along the dial the standards never turn. A stronger ML-KEM means a higher rank, and along the rank the cost is still exponential.</figcaption>
</figure>

The new algorithm is cheap in one direction only. If you made a system stronger by increasing $n$, it would cut through it. But the cost explodes with the rank: the machine-checked statement has $k^8$ in the exponent. And the standards get stronger precisely by raising $k$ and leaving $n$ at 256. As Cloudflare [put it](https://blog.cloudflare.com/pq-is-still-safe/), along that route the algorithm "isn't even really quasi-polynomial, but exponential".

The numbers are hard to picture. The paper itself says that for ML-KEM-512, the smallest parameter set, one of its subroutines would have to work on lattices of dimension greater than $2^{10400}$. The observable universe holds roughly $2^{266}$ atoms. The CIRG reviewers estimate that even $2^{1000}$ quantum operations "would be far below its cost". The attacks already known, themselves far out of reach, are vastly cheaper. Hence the word in the title: a [galactic algorithm](https://en.wikipedia.org/wiki/Galactic_algorithm) is one that wins on paper only at sizes no computer will ever see.

Three more facts keep this in proportion:

- **Nothing classical changed.** The reviewers report no improvement in attacks by ordinary computers on any mainstream lattice system.
- **Unstructured lattices came out stronger.** The attack needs the polynomial structure. For plain lattices the other three papers tighten the theoretical foundations, which the reviewers call "meaningful evidence" for their security.
- **The standards' authors agree.** IBM Research, whose cryptographers co-designed both lattice standards, [calls it](https://research.ibm.com/blog/anthropic-pqc-security) "a significant advance in theoretical cryptanalysis" that does "not currently pose a practical threat to either standard".

It is also the second result of this kind in five months. In July Anthropic [reported](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) that another of its models had found a symmetry nobody had exploited in HAWK, a candidate lattice signature scheme, cutting the expected cost of attacking its smallest version from $2^{64}$ to $2^{38}$, in about sixty hours of work.

## A joke that turned out to be a map

**Four days before the papers came out, a chart went round X that explains the mood better than any statement.** On 26 November a user called Binkg [posted](https://x.com/dummerspast39/status/2126004567640789114) an "AI math discoveries by how fucked we are tier list", with the caption "These are the proofs the labs aren't publishing". It was a joke about the rumours of that week. It has been seen more than a million times, and it is a rather good map.

<figure class="pq-fig">
<svg viewBox="0 0 600 314" role="img" aria-label="A redrawing of a tier list that circulated on X on 26 November 2026, ranking mathematical problems by how bad it would be if AI solved them. From the top: 'We're fucked' holds factoring, elliptic curves, P equals NP, SHA-256 and AES. 'Quantum fix is broken' holds lattices, code-based cryptography, SHA-3 and ChaCha20. 'Locks nobody uses' holds pairings, isogenies and HAWK. 'Rewrite the textbooks' holds the exponential time hypothesis, matrix multiplication, Smale's ninth problem and unique games. 'One guy gets a million dollars' holds Riemann, Navier–Stokes, Yang–Mills, Hodge and Birch and Swinnerton-Dyer. 'Numberphile uploads a video' holds VP versus VNP, Collatz, Goldbach and twin primes. Marked as resolved this autumn with a machine-checked proof: the exponential time hypothesis, Riemann and Navier–Stokes. Marked as attacked without being broken: HAWK and lattices.">
<rect x="16" y="12" width="112" height="42" rx="5" fill="#f87171"/>
<text x="72" y="31" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">WE'RE</text>
<text x="72" y="44" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">FUCKED</text>
<rect x="134" y="12" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="177" y="37.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Factoring</text>
<rect x="224" y="12" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="267" y="30.5" text-anchor="middle" font-size="9" fill="#e2e8f0">Elliptic curves</text>
<text x="267" y="43.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#94a3b8">Bitcoin, TLS</text>
<rect x="314" y="12" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="357" y="37.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">P = NP</text>
<rect x="404" y="12" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="447" y="37.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">SHA-256</text>
<rect x="494" y="12" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="537" y="37.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">AES</text>
<rect x="16" y="58" width="112" height="42" rx="5" fill="#fdba74"/>
<text x="72" y="77" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">Quantum fix</text>
<text x="72" y="90" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">is broken</text>
<rect x="134" y="58" width="86" height="42" rx="5" fill="#23232f" stroke="#f59e0b" stroke-width="2"/>
<text x="177" y="76.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Lattices</text>
<text x="177" y="89.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fbbf24">attacked</text>
<rect x="224" y="58" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="267" y="83.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Code-based</text>
<rect x="314" y="58" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="357" y="83.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">SHA-3</text>
<rect x="404" y="58" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="447" y="83.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">ChaCha20</text>
<rect x="494" y="58" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<rect x="16" y="104" width="112" height="42" rx="5" fill="#fde047"/>
<text x="72" y="123" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">Locks</text>
<text x="72" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">nobody uses</text>
<rect x="134" y="104" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="177" y="129.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Pairings (zk)</text>
<rect x="224" y="104" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="267" y="129.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Isogenies</text>
<rect x="314" y="104" width="86" height="42" rx="5" fill="#23232f" stroke="#f59e0b" stroke-width="2"/>
<text x="357" y="122.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">HAWK</text>
<text x="357" y="135.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fbbf24">attacked</text>
<rect x="404" y="104" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<rect x="494" y="104" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<rect x="16" y="150" width="112" height="42" rx="5" fill="#86efac"/>
<text x="72" y="169" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">Rewrite the</text>
<text x="72" y="182" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">textbooks</text>
<rect x="134" y="150" width="86" height="42" rx="5" fill="#23232f" stroke="#2dd4bf" stroke-width="2"/>
<text x="177" y="162.0" text-anchor="middle" font-size="9" fill="#e2e8f0">Exponential Time</text>
<text x="177" y="175.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Hypothesis</text>
<text x="177" y="188.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="#5eead4">✓ this autumn</text>
<rect x="224" y="150" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="267" y="168.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Matrix</text>
<text x="267" y="181.5" text-anchor="middle" font-size="9" fill="#e2e8f0">multiplication</text>
<rect x="314" y="150" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="357" y="175.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Smale's 9th</text>
<rect x="404" y="150" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="447" y="175.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Unique Games</text>
<rect x="494" y="150" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<rect x="16" y="196" width="112" height="42" rx="5" fill="#93c5fd"/>
<text x="72" y="215" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">One guy</text>
<text x="72" y="228" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">gets $1M</text>
<rect x="134" y="196" width="86" height="42" rx="5" fill="#23232f" stroke="#2dd4bf" stroke-width="2"/>
<text x="177" y="214.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Riemann</text>
<text x="177" y="227.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#5eead4">✓ this autumn</text>
<rect x="224" y="196" width="86" height="42" rx="5" fill="#23232f" stroke="#2dd4bf" stroke-width="2"/>
<text x="267" y="214.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Navier–Stokes</text>
<text x="267" y="227.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#5eead4">✓ this autumn</text>
<rect x="314" y="196" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="357" y="221.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Yang–Mills</text>
<rect x="404" y="196" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="447" y="221.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Hodge</text>
<rect x="494" y="196" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="537" y="214.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Birch &</text>
<text x="537" y="227.5" text-anchor="middle" font-size="9" fill="#e2e8f0">Swinnerton-Dyer</text>
<rect x="16" y="242" width="112" height="42" rx="5" fill="#c4b5fd"/>
<text x="72" y="261" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">Numberphile</text>
<text x="72" y="274" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">uploads a video</text>
<rect x="134" y="242" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="177" y="267.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">VP ≠ VNP</text>
<rect x="224" y="242" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="267" y="267.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Collatz</text>
<rect x="314" y="242" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="357" y="267.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Goldbach</text>
<rect x="404" y="242" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="447" y="267.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Twin primes</text>
<rect x="494" y="242" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<rect x="134" y="292" width="14" height="12" rx="3" fill="#23232f" stroke="#2dd4bf" stroke-width="2"/><text x="154" y="302" font-size="11" fill="#94a3b8">resolved, machine-checked proof</text>
<rect x="360" y="292" width="14" height="12" rx="3" fill="#23232f" stroke="#f59e0b" stroke-width="2"/><text x="380" y="302" font-size="11" fill="#94a3b8">attacked, not broken</text>
</svg>
<figcaption>The tier list posted by <a href="https://x.com/dummerspast39/status/2126004567640789114">Binkg on X</a> on 26 November, redrawn, with my marks for what has happened since September. The results have been moving up the chart.</figcaption>
</figure>

Read it from the bottom. The lowest tier is the famous puzzles whose solution would change nothing outside mathematics ("Numberphile uploads a video", after [the YouTube channel](https://www.youtube.com/@numberphile)). Above it, the million-dollar Millennium problems. Then the results that force textbooks to be rewritten, then the locks nobody uses, then the tier the chart calls "quantum fix is broken", and at the top the locks everything runs on.

Now mark what has happened since September. I wrote about [Navier–Stokes](/en/blog/navier-stokes-blows-up) and [the Riemann hypothesis](/en/blog/riemann-hypothesis-proof), both in the million-dollar row, and about the exponential time hypothesis, in the textbook row. HAWK, dented in July, is in "locks nobody uses". And lattices sit in "quantum fix is broken", the row the papers of 30 November reached, with an attack that is real and galactically far from breaking anything.

Two things stand out. The results have been climbing, one row at a time. And the top row includes factoring and elliptic curves, the two public-key locks in everyday use, which need no new mathematics at all to fall: the algorithm has existed since 1994 and only the machine is missing.

## So why hurry, if nothing is broken?

**Here is the part that looks like a contradiction: an attack appears on the new locks, and the response is to install the new locks faster.** I see four reasons, and they hold together.

**The old locks are the ones in danger.** A galactic attack on lattices does nothing for RSA or elliptic curves, which fall to Shor's algorithm at a tiny fraction of that cost. The reviewers say it directly: delaying "would prolong reliance on existing systems that can be broken with far fewer quantum resources".

**Recorded traffic does not wait.** Whatever is harvested this year is protected only by the old locks.

**The evidence behind every lock just got weaker.** This is the one I find most important, and it is what the government statement actually says. "People have tried for decades and failed" is strong evidence when the people are a few hundred specialists. It is weaker when a new kind of mathematician has arrived that reads everything, does not tire, and has now produced a 283-page result in a field where a human expert might publish a handful of papers a year. The reviewers expect the attack "will be improved in the near future" and say the open question is whether improvements reach the standards. [Scott Aaronson](https://scottaaronson.blog/?p=10405), who works on quantum computing, wrote that he is "deeply uncomfortable with any cryptosystem whose security rests only on constant factors".

**Changing locks takes a decade.** Cloudflare started in 2019 and says 73% of the human traffic it carries is now post-quantum encrypted. Most organisations have not begun to list where their keys are.

That is also why the cryptographers' advice is more than "migrate". They ask adopters to choose the highest security level they can afford, to combine an old lock and a new one so that both must fail (a *hybrid*), to build systems where a scheme can be swapped quickly, and they ask NIST to standardise more schemes built on different mathematics, "even at some cost in efficiency".

I should be honest about what the public record does not explain. Cloudflare's chief executive wrote that his company had been "briefed on something" and told people to assume anything using RSA or elliptic curves was affected. Nothing published supports that for elliptic curves. Jonas Nick, co-author of Bitcoin's signature standard, [called the evidence](https://www.coindesk.com/business/2026/12/03/bitcoin-slid-on-a-cryptography-warning-that-never-said-which-systems-were-at-risk) "very thin", and the developer Jameson Lopp said of the warnings: "They aren't actually saying anything concrete." I only know what is public, and what is public is the mathematics above.

## Bitcoin: a different lock, the same deadline

**Bitcoin fell [about 10% in a day](https://finance.yahoo.com/markets/crypto/articles/bitcoin-plunges-10-nsa-big-103011116.html), to around 53,500 dollars, with a low near 50,800, its lowest level since August 2024.** Ether lost about 8%.

The lattice papers have nothing to do with it. Bitcoin uses no lattices: it signs transactions with elliptic curves (a curve called [secp256k1](https://en.bitcoin.it/wiki/Secp256k1)) and protects addresses with the hash function SHA-256. The cryptographer Nadim Kobeissi pointed out that the result does not concern RSA and does not affect Bitcoin or Ethereum as they are deployed today.

But the fall pointed at something true. Bitcoin's lock is the old kind, the kind Shor's algorithm opens, and Bitcoin is worse placed than a bank to change it, for two reasons.

**Its keys are public and stay public.** A Bitcoin address is a fingerprint (a hash) of a public key, and the key itself appears on the ledger only when the coins are spent. Anyone who reuses an address, or holds coins in the oldest formats that published the key outright, has it exposed for good. Glassnode, an analytics firm, [counted them in May](https://research.glassnode.com/measuring-bitcoins-quantum-exposed-supply/): 6.04 million BTC, 30.2% of all coins issued. By October it was 31.2%.

<figure class="pq-fig">
<svg viewBox="0 0 600 162" role="img" aria-label="Bitcoin supply by exposure of its public keys, Glassnode, May 2026. 9.6 percent, 1.92 million BTC, is exposed by design: the oldest outputs, bare multisig and Taproot. 20.6 percent, 4.12 million BTC, is exposed by use: reused addresses and partial spends. 69.8 percent has no key exposed while at rest.">
<rect x="40" y="62" width="49.9" height="38" fill="#f59e0b"/>
<rect x="89.9" y="62" width="107.1" height="38" fill="#fbbf24" opacity="0.6"/>
<rect x="197.0" y="62" width="363.0" height="38" fill="#2dd4bf" opacity="0.35"/>
<path d="M40 52 v-8 h157.0 v8" fill="none" stroke="#fbbf24" stroke-width="1.2"/>
<text x="40" y="32" font-size="12.5" font-weight="700" fill="#fbbf24">6.04M BTC with a public key visible on the ledger (30.2%)</text>
<line x1="65.0" y1="100" x2="65.0" y2="118" stroke="#64748b"/>
<text x="40" y="132" font-size="11.5" fill="#fbbf24">exposed by design</text>
<text x="40" y="148" font-size="11" fill="#94a3b8">1.92M BTC · 9.6%</text>
<line x1="143.5" y1="100" x2="143.5" y2="118" stroke="#64748b"/>
<text x="151.5" y="132" font-size="11.5" fill="#fbbf24">exposed by use</text>
<text x="151.5" y="148" font-size="11" fill="#94a3b8">4.12M BTC · 20.6%</text>
<text x="378.5" y="79" text-anchor="middle" font-size="12" fill="#e2e8f0">key hidden while at rest</text>
<text x="378.5" y="94" text-anchor="middle" font-size="11" fill="#e2e8f0">13.96M BTC · 69.8%</text>
</svg>
<figcaption>“Exposed by design” covers the earliest coins, which published the key outright, and Taproot. “Exposed by use” is address reuse: the key was revealed by an earlier spend. Source: Glassnode, May 2026.</figcaption>
</figure>

**Nobody can change the lock for you.** A bank rotates its keys over a weekend. On a blockchain each owner has to move their own coins with their own key, and coins whose owners are dead, or lost the key, or are [Satoshi Nakamoto](https://en.wikipedia.org/wiki/Satoshi_Nakamoto), Bitcoin's vanished creator, cannot move at all.

## What cryptocurrencies would have to change

**Three things, and the hard one is not technical.**

**First, stop exposing keys.** [BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki), a draft proposal, adds a new kind of address that removes the path by which the newest address format (Taproot) reveals its key. It is a compatible upgrade, a *soft fork*. Its authors are clear about its limit: it protects coins at rest, and it does not protect a transaction during the minutes between being broadcast and being confirmed, when the key is visible and the coins have not moved yet.

**Second, new signatures, and they are big.** A Bitcoin signature today is 64 bytes. The post-quantum ones are not.

<figure class="pq-fig">
<svg viewBox="0 0 600 170" role="img" aria-label="Signature sizes in bytes. A Bitcoin Schnorr signature is 64 bytes. ML-DSA-44, the smallest lattice signature in the NIST standard, is 2,420 bytes, about 38 times larger. SLH-DSA-SHA2-128s, the smallest hash-based one, is 7,856 bytes, about 123 times larger.">
<text x="20" y="41" font-size="12.5" fill="#e2e8f0">Schnorr (Bitcoin today)</text>
<rect x="200" y="24" width="4.0" height="24" rx="3" fill="#2dd4bf" opacity="1"/>
<text x="214.0" y="41" font-size="12" fill="#94a3b8">64 bytes</text>
<text x="20" y="91" font-size="12.5" fill="#e2e8f0">ML-DSA-44 (lattices)</text>
<rect x="200" y="74" width="101.7" height="24" rx="3" fill="#f59e0b" opacity="1"/>
<text x="311.7" y="91" font-size="12" fill="#94a3b8">2,420 bytes · 38×</text>
<text x="20" y="141" font-size="12.5" fill="#e2e8f0">SLH-DSA-128s (hashes)</text>
<rect x="200" y="124" width="330.0" height="24" rx="3" fill="#fbbf24" opacity="0.75"/>
<text x="520.0" y="141" text-anchor="end" font-size="12" font-weight="700" fill="#1a1a24">7,856 bytes · 123×</text>
</svg>
<figcaption>Sizes from NIST FIPS 204 and FIPS 205. The lattice signature is the compact post-quantum option; the one that relies only on hash functions is three times larger again.</figcaption>
</figure>

Every signature is stored by every node forever, and block space is what users bid for. Signatures forty times larger mean fewer transactions per block or bigger blocks, a fight Bitcoin has had before. There is an irony too: the compact option is the lattice family, the one whose long-term standing just took a knock, while the family that rests only on hash functions is the bulky one. Ethereum's route is to let each account choose its own signature scheme (its researchers keep [a task list](https://ethresear.ch/t/tasklist-for-post-quantum-eth/21296) of everything else that has to change), and Vitalik Buterin sketched in 2024 [an emergency plan](https://ethresear.ch/t/how-to-hard-fork-to-save-most-users-funds-in-a-quantum-emergency/18901): roll back to before the theft, freeze ordinary accounts and let owners reclaim funds by proving they know the seed behind the key.

**Third, a deadline for the coins that never move.** [BIP-361](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki), also a draft, proposes one: about three years after activation the network would stop accepting payments to the vulnerable address types, and two years after that it would stop accepting the old signatures at all. Coins not migrated by then become unspendable unless their owner can prove ownership another way, and for the oldest format no such way is known. The alternative is to leave those coins, roughly a million of them attributed to Satoshi, for whoever builds the machine first. Freezing other people's money or leaving it to a thief: that is a question about what Bitcoin is, and no algorithm answers it. Adam Back, one of its earliest contributors, argued in April for optional upgrades over a forced freeze.

None of these proposals has an activation date.

## What to take from it

- **Nothing was broken this week.** The new attack on lattices is real mathematics and, at the sizes in use, galactically out of reach. The statements say so themselves.
- **The warning is about the old locks and about time.** RSA and elliptic curves are the ones a quantum computer opens cheaply, traffic is being recorded now, and replacing cryptography takes years.
- **What changed is who is doing the mathematics.** Every lock is a conjecture supported by failed attempts, and there is a new and tireless source of attempts. I would expect more results like this one, and the sensible response is the one the cryptographers give: hybrids, the highest security level, and systems built so a scheme can be replaced.
- **Bitcoin's problem is governance.** The mathematics of the fix exists. The decision about three in ten coins with exposed keys, and about the ones nobody will ever move, does not.
- **If you run systems,** the useful question is how long it would take you to find and replace every RSA and elliptic-curve key you depend on. For most organisations nobody knows the answer.

For anyone reading this on a phone and wondering whether to do something tonight: no. Your browser has probably been using a post-quantum key exchange for a couple of years without telling you.

---

*Sources: the [joint statement of ONCD, NSA and CISA](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) and the companies' statement as published by [Anthropic](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) and [OpenAI](https://openai.com/index/joint-statement-post-quantum-cryptography/); Anthropic's [four lattice papers and their Lean formalisation](https://github.com/anthropics/formal-math/tree/main/lattices); the [CIRG assessment](https://cirg.org/statements/1/); [IBM Research](https://research.ibm.com/blog/anthropic-pqc-security), [Cloudflare](https://blog.cloudflare.com/pq-is-still-safe/) and [Scott Aaronson](https://scottaaronson.blog/?p=10405) on the result; NIST's [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final), [204](https://csrc.nist.gov/pubs/fips/204/final) and [205](https://csrc.nist.gov/pubs/fips/205/final); Glassnode's [measurement of exposed supply](https://research.glassnode.com/measuring-bitcoins-quantum-exposed-supply/); [BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki) and [BIP-361](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki). Prices are those reported by Unchained and CoinDesk on 3 December 2026.*
