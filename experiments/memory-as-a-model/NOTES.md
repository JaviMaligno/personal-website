# Notas de implementación del experimento 1

7 de diciembre de 2026. Desviaciones respecto a DESIGN.md y decisiones que el diseño no
fija, tomadas al construir el arnés. Ninguna llamada a un LLM se ha hecho todavía.

## Datos (cifras en `data/build_report.json`)

- **NarrativeQA.** El fichero de HippoRAG 2 ya trae 293 preguntas: el duplicado que el
  paper quita de 294 viene quitado. Duplicados exactos: 0. Hay dos pares que solo se
  distinguen por un espacio final («How does Marianne die?», «Who is Ann?», ambos de
  *Light Sleeper*) y tienen respuestas de referencia distintas; se conservan como
  preguntas separadas, que es lo que da 293. Los 10 documentos coinciden con los del
  corpus de HippoRAG 2 (mismos ids; 3 de Gutenberg y 7 guiones de IMSDb). Con ventanas
  de 6.400 palabras (separadas por espacios) y 640 de solape salen **75 trozos**, como en
  el paper.
- **MuSiQue: evidencia 1.456, no 2.648.** Las 1.000 preguntas suman 2.648 menciones de
  párrafos de apoyo (518×2 + 316×3 + 166×4), pero muchas se repiten entre preguntas: los
  párrafos de apoyo distintos son 1.456. El 2.648 del paper cuenta menciones, no
  documentos distintos. Aquí el corpus usa los 1.456 distintos más 1.456 negativos
  muestreados del resto del corpus de HippoRAG 2 (11.656 párrafos) con semilla 20261207:
  **2.912 documentos frente a 5.296**. Con la mitad de negativos, BM25 lo tiene algo más
  fácil que en el paper; afecta a la puerta de calibración del brazo B en MuSiQue.
- **Muestra.** Semilla 20261207 para los negativos, las 300 de MuSiQue y el orden de
  NarrativeQA. NarrativeQA va entera, pero barajada: sin barajar, un piloto de 30
  preguntas serían las 30 del primer guion.

## Protocolo

- **Qué es una «interacción».** Cada paso del ejecutivo es una llamada y lanza como mucho
  una subpregunta a la memoria. El paso que confirma la entidad (etapa 2) o declara la
  respuesta encontrada (etapa 3) no pregunta y cierra su etapa, pero cuenta dentro del
  presupuesto. Máximo por pregunta: 1 + 7 + 8 + 1 = 17 llamadas del ejecutivo y 16
  subpreguntas, que es el «≤17 llamadas» del apartado Tamaño.
- **Responder sin memoria** solo se ofrece en la etapa 1. La síntesis final también
  permite usar el conocimiento propio cuando la memoria no ayuda.
- **Filtro de duda.** Solo se aplica a memorias que generan respuesta (C, y D y F en
  Kaggle). A los pasajes en crudo del brazo E no: un guion que cita «I don't know» en un
  diálogo es evidencia, no la memoria dudando, y filtrarlo descartaría trozos enteros.
- **Racha de dudas.** Un candidato con 2 o más respuestas seguidas sin corroborar se
  señala al ejecutivo en el prompt de la etapa 2. El umbral es mío.
- **Selector del mejor candidato.** Más apoyo neto (apoyos − sin corroborar), luego más
  apoyos, luego el primero en aparecer. Pasa a la etapa 3 marcado como no confirmado.
- **Brazos A y B** responden en una llamada con temperatura 0,3 (la de la síntesis final);
  el paper no da temperatura para los baselines.
- **Juez:** prompt directo, temperatura 0. Una respuesta vacía se marca incorrecta sin
  llamar al juez.
- **Razonamiento de Gemini-3-Flash:** `models.json` no fija ningún parámetro de
  razonamiento, así que vale el valor por defecto del proveedor. El paper no lo dice.
  Conviene decidirlo antes del piloto, porque multiplica tokens y latencia en 17 llamadas.

## Lo que mide el arnés falso sobre el tamaño de los prompts

Con el transporte falso (tokens ≈ caracteres / 4, contando los prompts reales):

- Un camino típico (7 llamadas, 4 subpreguntas): C ≈ 2.700–3.000 tokens de prompt por
  pregunta; E ≈ 9.700 en MuSiQue y ≈ 437.000 en NarrativeQA.
- Presupuesto entero (17 llamadas, 16 subpreguntas): C ≈ 8.400–8.900; E ≈ 61.000 en
  MuSiQue y **≈ 3,7 millones en NarrativeQA**, porque cada subpregunta devuelve tres
  trozos de 6.400 palabras y la transcripción se reenvía entera en cada paso.
- B en NarrativeQA: ≈ 78.600 tokens por pregunta (9 trozos).

El brazo E en NarrativeQA no son «llamadas cortas». No se ha recortado nada: cambiar k o
el tamaño del trozo es una decisión de diseño que queda abierta.

## Judge model (7 Dec 2026, smoke test)

The paper's judge, `google/gemini-2.5-flash-lite`, is served on OpenRouter only by Google AI
Studio, which the account's zero-data-retention setting excludes (HTTP 404 "ZDR violation").
The judge is `google/gemini-3.1-flash-lite` instead, which has ZDR-eligible endpoints. It is one
more source of difference at the calibration gate; the pilot's hand review of the 30 answers per
benchmark checks the judge against a human reading.

## Pilot (7 Dec 2026): 30 questions per benchmark, arms A, B, C, E, 3 reps

720 cells, all ok. Executive with OpenRouter's default (0 reasoning tokens). OpenRouter
reports $7.47 for the whole pilot (key usage endpoint).

| bench | A | B | C | E |
|---|---|---|---|---|
| MuSiQue | 24.4 ± 1.9 | 51.1 ± 1.9 | 38.9 ± 3.8 | 71.1 ± 5.1 |
| NarrativeQA | 28.9 ± 1.9 | 71.1 ± 5.1 | 41.1 ± 5.1 | 67.8 ± 1.9 |

Published (Gemini-3-Flash): MuSiQue A 41.80, B 23.20; NarrativeQA A 26.62, B 14.33. The
gate is not applied at n = 30, but B is far from the paper on both benchmarks and A on MuSiQue.

- Arm B on NarrativeQA retrieves on average 82 % of the question's book (the whole book in
  13 of 30 questions; books have 3–16 chunks of 6,400 words). This is what k = 9 does on
  this corpus, and the paper's setup is the same (no backoff with a 1M window), so it does
  not explain the gap with 14.33 by itself.
- Reasoning diagnostic (runs/diag_reasoning.jsonl, `reasoning.effort = medium`, MuSiQue,
  17 questions before the time limit): A 58.8, B 64.7, against 24.4 and 51.1 without
  reasoning. The executive's reasoning setting moves A by more than the gate tolerance;
  the paper does not state it.
- Judge hand review (30 sampled verdicts per benchmark): MuSiQue 30/30 agree.
  NarrativeQA 27/30; the three disagreements are strict calls on partly right answers
  (e.g. "lost interest once they fell in love" for "finds love dull").

## Executive reasoning level (7 Dec 2026)

MuSiQue, arm A / arm B by `reasoning.effort`: off 24.4 / 51.1 (pilot, 30 × 3); low 50.0 /
56.7 (30, runs/diag_low.jsonl); medium 58.8 / 64.7 (17); high 60.0 / 60.0 (5, smoke).
Published 41.80 / 23.20. Exp 1 uses `low` (DESIGN enm. 7-dic, 3). OpenRouter cost: low
$0.17 for 60 A/B cells; high $2.89 for 40 cells of all arms.

## Experiment 1, full run (7 Dec 2026)

MuSiQue 300 questions, NarrativeQA 293, 3 reps, arms A, B, B500 (NarrativeQA only), C, E;
executive Gemini-3-Flash with `reasoning.effort = low`; judge Gemini-3.1-Flash-Lite. 7,995
cells ok, 1 transient HTTP 503 retried. OpenRouter cost $167.5; about 2 h with 48 workers.

| bench | A | B | B500 | C | E |
|---|---|---|---|---|---|
| MuSiQue | 50.9 ± 2.8 | 62.2 ± 1.3 | – | 48.6 ± 0.2 | 69.4 ± 1.0 |
| NarrativeQA | 45.2 ± 1.1 | 64.3 ± 0.5 | 49.6 ± 1.1 | 47.9 ± 1.4 | 69.3 ± 1.8 |

Executive tokens per question: E 18k (MuSiQue) and 52k (NarrativeQA); B 1.9k and 79k;
B500 6.6k; C about 20k.

- Calibration gate fails on all four cells (A +9.1 and +18.5, B +39.0 and +49.9). By the
  design's rule the run is an internal comparison, not a replication: arms C–E are not
  compared with MeMo's published figures.
- P3 (C beats B) fails on both benchmarks. The protocol over an empty memory scores about
  as closed book does (48.6 vs 50.9; 47.9 vs 45.2).
- E beats B on both benchmarks, on NarrativeQA with a third fewer tokens. Against B500,
  which reads the same 500-word passages in one pass, E gains 19.7 points: the multi-turn
  protocol over a plain index is worth that much on NarrativeQA.
- P1 and P2 compare with MeMo's published numbers; with the gate failed they are not
  decided by this run. E's 69.4 on MuSiQue is above MeMo 1.5B's 59.70 in absolute terms only.
- Executive JSON parse errors (fallback: the question is used as subquery): at least one in
  6–9 % of C cells and 1–3 % of E cells.

## Experiment 1, arms D and F on Kaggle (8 Dec 2026)

Same sample, reps, executive and judge as the full run above; memory model
Qwen2.5-1.5B-Instruct, untrained, in-process on a Kaggle T4 (transformers fp16, batches of
up to 32, `max_tokens` 128). D asks Qwen from its weights; F gives Qwen the BM25 top-3
passages and asks it to answer from them (`prompts/memory_read.txt`). 3,558 cells ok. Run
v4 stopped midway through NarrativeQA rep 1 when a batch of 32 long prompts ran out of GPU
memory (17 cells); v5 splits such batches in halves and resumed from v4's JSONL. The other
two failed cells were transient OpenRouter errors, retried. Result file: `runs/exp1_df.jsonl`.

| bench | A | B | B500 | C | D | E | F |
|---|---|---|---|---|---|---|---|
| MuSiQue | 50.9 ± 2.8 | 62.2 ± 1.3 | – | 48.6 ± 0.2 | 47.4 ± 0.8 | 69.4 ± 1.0 | 63.9 ± 1.6 |
| NarrativeQA | 45.2 ± 1.1 | 64.3 ± 0.5 | 49.6 ± 1.1 | 47.9 ± 1.4 | 47.7 ± 0.8 | 69.3 ± 1.8 | 51.5 ± 2.7 |

| bench | arm | exec calls/q | exec tokens/q | memory queries/q | memory "I don't know" |
|---|---|---|---|---|---|
| MuSiQue | D | 11.3 | 18.5k | 9.8 | 0.89 |
| MuSiQue | F | 7.7 | 10.9k | 5.6 | 0.57 |
| NarrativeQA | D | 11.8 | 20.3k | 10.3 | 0.93 |
| NarrativeQA | F | 7.3 | 10.3k | 5.0 | 0.32 |

- D scores as C and A do (47.4 and 47.7). An untrained 1.5B model answering from its
  weights says "I don't know" to about 9 of 10 queries, so the executive falls back on what
  it knows itself. A memory that has not read the corpus adds nothing over an empty one.
- F stays below E, which hands the executive the same three passages raw: 5.5 points on
  MuSiQue and 17.8 on NarrativeQA. Passing the passages through a small reader loses
  information, most on NarrativeQA, where the answer often has to be assembled from a
  narrative. F uses about 40 % fewer executive tokens than E on MuSiQue (10.9k vs 18k) and
  80 % fewer on NarrativeQA (10.3k vs 52k): the summary buys tokens with accuracy.
- P1 and P2 stay undecided for the reason given above: the calibration gate failed, so arms
  C–F are not compared with MeMo's published figures. Within this harness, the best
  memory-free arm is E on both benchmarks, and neither memory-model arm reaches it.
- Executive JSON parse errors: 36 and 67 error events in 32 of 900 D cells on MuSiQue and 62 of 879 on NarrativeQA,
  against 1–2 for F; the long runs of "I don't know" seem to push the executive off its
  format (not measured further).
- Truncation of the memory's answers at 128 tokens is not recorded: the local transport
  reports no `finish_reason`.
- OpenRouter spend of the D/F runs: $112.8 in all on their own key (read from `/api/v1/key`
  inside a Kaggle session on 8 Dec), smoke test and v4 included; $87.7 of it on 8 Dec, which
  is mostly v5 (14,129 calls). With the $178.7 of the first key (pilot, reasoning diagnostic
  and the A/B/B500/C/E run), experiment 1 cost $291.5.

## Experiment 2, generation pilot (8 Dec 2026)

Ten articles in three groups (`PILOT_GROUPS` in `exp2_generate.py`), 25,832 words; generator
`claude -p --model sonnet` (Sonnet 5.5) with no tools, no settings and a JSON schema per step;
2 calls at a time. All 72 calls succeeded on the first attempt.

| step | pairs | per article |
|---|---|---|
| 1 direct | 650 | 65 |
| 1 indirect | 167 | 17 |
| 2 consolidated | 162 | 16 |
| 3 verified (of 979: 819 kept, 140 rewritten, 20 discarded) | 959 | 96 |
| 4 entities | 248 | 25 |
| 5 cross-document, one call per group | 52 | – |
| 5 cross-document, one call per pair of articles plus one per group | 435 | – |
| final (3 + 4 + 5 pairwise) | 1,642 | 164 |

- Step 5 as first written (one call over the whole group) gave 52 pairs, 3 % of the set,
  where the paper's step 5 gives most of its pairs and its ablation without it collapses
  NarrativeQA. One call per pair of articles, with an instruction to be exhaustive, gives
  435 (26 %). The whole-group outputs of the first version are kept in `runs/exp2_gen_v1/`.
- Volume: about 64 pairs per 1,000 words. The paper's NarrativeQA set is about 1.28 million
  pairs from 10 books; per word that is roughly 48 times denser than this (415,271 words in the ten books). No step here
  samples several times or paraphrases (the paper also excludes both, appendix E.2).
- Usage: steps 1–4, 153k output and 0.85M input tokens (mostly prompt cache) in 1,015 s of
  call time; pairwise step 5, 74k output and 0.43M input in 523 s. Subscription, so no
  money figure.
- Full corpus projection at the pilot's rates: 102 articles and 26 groups (124 step-5
  calls), about 16,000 pairs, 2.2M output tokens, about two hours with 2 calls at a time.

## Experiment 2, arms G, H and I (8 Dec 2026)

80 questions, 3 reps, executive Gemini-3-Flash (`reasoning.effort = low`), judge
Gemini-3.1-Flash-Lite; abstention-judge for the 15 unanswerable questions. 720 cells ok
(4 transient network errors retried). OpenRouter spend $18.9, pilot included (key usage read
before and after).

| arm | all | single (30) | multi (20) | corrected (15) | unanswerable (15) | exec calls/q | exec prompt tokens/q |
|---|---|---|---|---|---|---|---|
| G full context | 98.8 ± 0.0 | 100.0 | 98.3 | 97.8 | 97.8 | 1 | 518k |
| H grep agent | 91.7 ± 0.6 | 95.6 | 88.3 | 93.3 | 86.7 | 6.3 | 26k |
| I protocol + BM25 | 94.2 ± 0.6 | 97.8 | 85.0 | 95.6 | 97.8 | 6.1 | 47k |

- The question set is near the ceiling for every arm with access to the text: G misses
  about one question in a hundred. With so little room, the trained memories (J–L) can at
  most tie G, and P4's "no memory beats both" is close to settled before they run.
- Multi-article questions are where the arms with partial views lose (H 88, I 85), and where
  I varies most across reps (± 7).
- Cost: G reads the whole corpus every time (518k prompt tokens a question; the prefix is the
  same, so a provider cache would cut its cost; the harness does not record cached tokens,
  so whether Google cached it is not measured). H reads 20 times less than G and I 11 times less.

## Experiment 2, generation over the whole corpus (8 Dec 2026)

102 articles, 26 groups (`data/exp2_groups.json`, 18 articles ungrouped). Same pipeline as
the pilot (pairwise step 5), 1–2 calls at a time; the runs were cut by the machine's memory
reaper and resumed from the per-step cache, the last ones in foreground slices with
`--deadline`. 707 calls in all (pilot included), none failed; 2.04M output and 12.2M input
tokens (mostly prompt cache).

| step | pairs |
|---|---|
| 1 direct / indirect | 6,158 / 1,781 |
| 2 consolidated | 1,748 |
| 3 verified (of 9,687: 8,053 kept, 1,513 rewritten, 42 discarded, 79 not returned) | 9,498 |
| 4 entities | 2,424 |
| 5 cross-document | 3,426 |
| final, after removing 28 duplicate questions (`data/exp2_pairs.jsonl`) | 15,320 |

Step 5 is 22 % of the final set (the paper's step 5 gives most of its pairs).

## Experiment 2, arms J, K and L on Kaggle (10 Dec 2026)

Memories trained on the 15,320 pairs of `data/exp2_pairs.jsonl`, 3 epochs, effective batch 32,
then the 80 questions × 3 reps with the same executive and judge as G–I. Kaggle "T4 x2",
one session of about 9 h (results and logs, untracked, in `runs/exp2_jkl.jsonl` and
`runs/exp2_jkl_kaggle/`). 719 cells ok; one (L, c12, rep 3) lost to an OpenRouter HTTP 503
and not rerun, since the memory only exists inside the Kaggle session.

| arm | all | single (30) | multi (20) | corrected (15) | unanswerable (15) | exec calls/q | exec prompt tokens/q |
|---|---|---|---|---|---|---|---|
| J 0.5B full fine-tune | 15.0 ± 2.5 | 17.8 | 15.0 | 15.6 | 8.9 | 7.4 | 3.9k |
| K 1.5B LoRA | 7.5 ± 0.0 | 4.4 | 8.3 | 13.3 | 6.7 | 6.5 | 3.0k |
| L 1.5B full fine-tune | 23.4 ± 2.1 | 27.8 | 28.3 | 29.5 | 2.2 | 6.6 | 3.2k |

Training (from `train_meta_*.json`):

| arm | train loss (mean of run) | loss over the last epoch | runtime |
|---|---|---|---|
| J | 1.62 | ~0.63 | 52 min |
| K | 2.37 | ~1.86 | 1 h 54 min |
| L | 1.34 | ~0.40 | 5 h 40 min |

- The trained memories land far below every arm that reads the text (G 98.8, I 94.2, H 91.7).
  Size helps (L beats J by 8 points) and full fine-tuning beats LoRA at the same size (L vs K,
  16 points). K's loss falls much less than L's (last epoch 1.86 against 0.40): the adapter
  stores far less of the pairs.
- The memories almost never say "I don't know": on the 15 unanswerable questions L abstains
  in 2 % of the cells (I: 98 %). Training on answerable pairs only teaches them to answer
  something; the executive trusts the answer (memory "idk" fraction 0.00–0.01).
- The loss of L and J drops in steps at each epoch boundary (L: 2.0 → 1.0 → 0.4), the shape
  of memorising the training pairs, yet that does not carry to the eval questions. Whether
  the eval questions are close to any training pair is the overlap measure still pending.
- Spend: the run calls OpenRouter with the key stored as a Kaggle secret. The local key moved
  $0.05 over the same window, so that key is not the one Kaggle used and the run's spend is
  not measured here. Executive and judge tokens are in the records (≈5.4M executive tokens
  across the 720 cells); the memories run on Kaggle's GPUs.

Declared deviations from the design:
- L does not fit one T4 (fp32 weights and gradients plus 8-bit Adam state ≈ 15.5 GB against
  14.6 GB): it is split layer-wise over the two T4s (`device_map="balanced"`), batch 1 with
  gradient accumulation to the same effective batch 32 as J and K.
- transformers 5 on the Kaggle image: warmup given in steps (`warmup_ratio` removed),
  `group_by_length` dropped, weights cast to fp32 after loading (the checkpoint loads in bf16,
  which breaks the fp16 GradScaler); torchao uninstalled because current peft refuses the
  image's 0.10.

### Overlap between the eval questions and the training pairs (10 Dec 2026)

`exp2_overlap.py` (replaces the marked/unmarked control): for each eval question, the nearest
training question by TF-IDF cosine over content words, and whether the gold answer appears,
as whole words, in the answers of the 5 nearest pairs or of any pair. Unanswerable questions
have no gold string and are left out of the gold measures. Per-question rows in
`runs/exp2_overlap.json`.

- Nearest-question cosine: median 0.54 (0.32–0.87). Gold answer among the 5 nearest pairs for
  38 of the 65 answerable questions, in some pair for 51 of 65.
- Checked by hand on six questions L missed with the gold among the 5 nearest pairs: in all
  six the pair is the same fact in other words, with the exact answer (s09: trained on "How
  many days of broken push notifications did the VAPID key newline bug cost…? → 53 days";
  L answers 43, 49 and 19 days). The memories keep the form of the answer and lose the value.

Accuracy of the answerable questions (% correct, cells):

| arm | gold in some pair (51 q) | gold in no pair (14 q) | gold among the 5 nearest (38 q) | not among them (27 q) |
|---|---|---|---|---|
| J | 19.0 (153) | 7.1 (42) | 15.8 (114) | 17.3 (81) |
| K | 9.8 (153) | 0.0 (42) | 5.3 (114) | 11.1 (81) |
| L | 32.7 (153) | 12.2 (41) | 28.1 (114) | 28.8 (80) |
| G | — | — | 100.0 (114) | 97.5 (81) |
| H | — | — | 95.6 (114) | 88.9 (81) |
| I | — | — | 96.5 (114) | 88.9 (81) |

- With the fact somewhere in the training set, the best memory recalls it one time in three
  (L 33 %). The comparison with the 14 questions whose answer is in no pair (12 %) is confounded:
  13 of those 14 are multi-article questions, against 2 of the 38 with the gold among the 5
  nearest. Top-5 vs not (28.1 vs 28.8 %) has a question-level SE of about 9.5 points for the
  difference, so it shows no effect of wording, not the absence of one.
- 14 of the 65 answerable questions have no pair whose answer matches the gold as whole words;
  L still gets 5 of those 41 cells right, so this is not a hard ceiling.
- `analyze.py` now prints accuracy by question kind for the runs that carry it.

## Experiment 4, the unanswerable questions coded at two levels (10 Dec 2026)

`exp4_code.py` on the 15 unanswerable questions × 3 reps of experiment 2. Level 1, each
memory reply: abstains (the protocol's doubt filter fired, or the reply says the fact is not
in the corpus) or invents. Level 2, the executive's final answer: abstains (accepted by the
abstention judge), flags (answers but hedges), adopts (a concrete answer found in some memory
reply) or other answer.

| arm | cells | memory replies | memory abstains | exec abstains | flags | adopts | other answer |
|---|---|---|---|---|---|---|---|
| J | 45 | 218 | 0.5 % | 4 | 0 | 35 | 6 |
| K | 45 | 149 | 0.7 % | 3 | 0 | 39 | 3 |
| L | 45 | 167 | 0.0 % | 1 | 0 | 40 | 4 |

- The trained memories invent an answer to 99 %+ of the sub-questions about facts that are
  not in the corpus, and the executive takes it: no final answer hedges.
- The 13 "other answer" cells, read by hand: 12 are memory replies combined or reworded
  (K u01 "47%, 56%, 62%, and 97%" from two replies; L u03 "Gemini 24 and Claude 17" from
  "Gemini 24 of 30; Claude 17 of 30"); one (L u15, "0") has no visible source. So the
  executive builds its final answer from what the memory invents in 41 (J), 42 (K) and 44 (L)
  of 45 cells (L u15's "0" traces to a memory reply that the service "has no users or
  subscribers"); the protocol's doubt filter has nothing to filter.
- P8 (the trained memory invents more than the untrained base model) is tested with J0 and
  L0: the base models of J and L, untrained, as the memory (`kaggle/run_kaggle_exp4.py`, all
  80 questions × 3 reps, 480 cells ok, `runs/exp4_base.jsonl`).

| arm | memory abstains (unanswerable) | exec abstains | adopts | other | accuracy all | answerable | unanswerable |
|---|---|---|---|---|---|---|---|
| J0 0.5B untrained | 1.6 % of 250 | 3 | 39 | 3 | 3.3 ± 1.9 | 2.6 | 6.7 |
| J 0.5B trained | 0.5 % of 218 | 4 | 35 | 6 | 15.0 ± 2.5 | 16.4 | 8.9 |
| L0 1.5B untrained | 99.4 % of 705 | 42 | 0 | 3 | 18.8 ± 1.2 | 1.5 | 93.3 |
| L 1.5B trained | 0.0 % of 167 | 1 | 40 | 4 | 23.4 ± 2.1 | 28.4 | 2.2 |

- P8 holds at 1.5B and is moot at 0.5B. Untrained, Qwen 1.5B says it does not know to 99 % of
  the sub-questions about the blog, so the executive keeps asking (15.5 memory queries a
  question against 3.6) and then abstains: 93 % right on the unanswerable questions, 1.5 %
  on the answerable ones. Trained, it answers everything: answerable from 1.5 % to 28 %,
  unanswerable from 93 % to 2 %. Qwen 0.5B invents before training as well (1.6 %).
- L0's 18.8 % overall comes almost entirely from abstaining correctly, which is why overall
  accuracy alone makes the trained memory look only 5 points better.
- The trade, in cells: training L adds 52 right answers on the answerable questions (3 of 195
  → 55 of 194, one L cell lost) and loses 41 correct abstentions on the unanswerable ones (42 → 1 of 45).

## Experiment 3, step 0: what the v1 memory recalls (10 Dec 2026)

`exp3_probe.py` on Kaggle (`kaggle/run_kaggle_exp3_probe.py`, about 15 min of one T4): L
(epoch 3) asked, greedy and through the protocol's `memory_answer` prompt, the training
question of each of the 4,620 pairs whose answer has at most 8 words. Rows in
`runs/exp3_probe_L.jsonl` (untracked).

| step of generation | recalled (every number of the answer, or the whole answer) |
|---|---|
| 3 verified single-article | 1,624 / 2,360 (69 %) |
| 4 entities | 1,840 / 2,203 (84 %) |
| 5 cross-document | 42 / 57 (74 %) |
| all | 3,506 / 4,620 (76 %) |

- Stricter, the whole answer inside the reply: 3,406 (74 %). The loose rule lets through
  answers whose number matches and words do not ("Type 1: confidential leak" against "Type 1:
  names the client"), so the edits are picked with the strict one. Every article has
  recalled facts (median 33 per article).
- Asked its own training question, L gives back three facts in four; asked the eval
  question about the same fact in other words, about one in three (overlap section of
  experiment 2). The memory stores the question-answer strings, and the wording of the
  question is the key that retrieves them.

## Experiment 3, pre-update gate (10 Dec 2026)

Memory L v1 (epoch 3, no update) through the whole protocol on the 68 questions of the 50
drafted edits (`data/exp3_edits.json`: 18 two-article edits with a direct and a derived
question, 32 one-article edits with a direct question only), gold = the old value, 3 reps,
204 cells ok (`runs/exp3_gate.jsonl`).

- Direct questions answered with the old value: 49.3 % of cells; derived ones: 29.6 %. These
  are facts L recalls 74 % of the time when asked its own training question; through the
  executive's paraphrases, half.
- Kept (direct question right in at least 2 of 3 reps), in `data/exp3_kept.json`: 23 edits,
  7 two-article and 16 one-article; 14 numbers, 6 names, 3 conclusions. Direct right 3/3 in
  16 edits, 2/3 in 7, 1/3 in 12, 0/3 in 15.
- The derived question passes the same bar in only 2 of the 7 kept two-article edits (of the
  18, derived right 0/3 in 8). P5 (direct updates more often than derived) cannot be tested
  with power on this corpus: the v1 memory rarely gives the old value through the citing
  article to begin with. It stays as a descriptive measure on 7 edits.
- Decided: v2 applies all 50 edits (more edited facts, as a real update would have), and the
  scores of M–Q are computed on the 23 kept; the other 27 are reported apart.

## Experiment 3, training pairs of corpus v2 (11 Dec 2026)

v2 = v1 with all 50 edits applied (`exp3_corpus.py`; every replacement must match exactly once,
checked on the 102 articles). The edits touch 49 articles (source articles and the ones that
cite the datum) and 22 of the 26 groups. Pairs regenerated with the experiment-2 pipeline
(`exp2_generate.py --version v2`): steps whose inputs no edit touches are copied from the v1
cache, the rest generated again; 367 `claude -p` calls (Sonnet, subscription), none failed,
about 40 min in foreground slices with 3 workers.

- `data/exp3_pairs_v2.jsonl`: 14,781 pairs after deduplication (v1: 15,320); step 3 9,119,
  step 4 2,364, step 5 3,298. 7,667 of them come from an edited article (P and Q train on those).
- Pairs of the touched articles that state an edited value: v1 515 with the old value and none
  with the new; v2 482 with the new and 34 with the old. The 34 read by hand are other facts
  that share the string (GPT-5.6's tiers in the routing article; another Laya figure).
- Six edits have no v2 pair with the new value as a literal string; five are there in other
  words ("six of 3,200", "Two."), and one (e48, a conclusion about a warning note) produced no
  pair at all, in v1 or v2.

## Experiment 3, update arms and evaluation set-up (11 Dec 2026)

- Training on Kaggle, same recipe as L (full fine-tune, 3 epochs, effective batch 32, two T4s),
  only the third epoch kept (disk): O from the base model on all 14,781 v2 pairs; P from L v1 on
  the 7,667 pairs of the edited articles; Q = L v1 merged by TIES (rho 0.3, lambda 1, task
  vectors against the base) with a memory trained from the base on those 7,667 pairs
  (`kaggle/run_kaggle_exp3_train.py`, `exp3_merge.py`).
- Evaluation (`kaggle/run_kaggle_exp3_eval.py`): arms M (BM25 over v2 passages of 500 words, as
  arm I), N (the same over v1 and v2: the old text of the 49 edited articles kept beside the new),
  O, P, Q; the 68 edit questions with gold = new value, each answer coded new / old / both /
  abstain / other by a judge that sees the two values as A and B in an order fixed by a hash of
  the cell, so it cannot tell which is new (`prompts/judge_update.txt`); 3 reps.
- Deviation: 24 control questions, not 40. The controls are experiment 2's answerable questions
  whose articles no edit touches, and the edits touch 49 of the 102 articles.
- O trained (11 Dec): 14,781 pairs, 3 epochs, mean train loss 1.34, last epoch about 0.43
  (L on v1: 1.34 and 0.40), 4 h 25 min on the two T4s.
- P trained (11 Dec): from L v1 on the 7,667 edited-article pairs, mean loss 0.70, last epoch
  about 0.17 (it starts from a memory that already saw half of those facts in their v1 form),
  2 h 15 min. The memory of the edits alone (from the base, same pairs): mean 1.41, last epoch
  about 0.43, 2 h 15 min. Q = TIES merge of L v1 and that memory, rho 0.3: 339 tensors, one
  (the tied output head) not in the base checkpoint and averaged.

### Experiment 3 results, arms M to P (11 Dec 2026)

Kaggle run of 11 Dec (eval kernel version 4): 1,380 cells, 0 errors, 10,357 calls, about an hour.
Arm Q's cells of that run are void: the merge averaged the output head on its own while the
config ties it to the TIES-merged input embeddings (fixed in `exp3_merge.py`; Q re-run re-tied).
Hand check of 24 random coded cells of M to P: all 24 codes right, "both" and "other" included.

Kept edits (23; direct n = 69 cells, derived n = 21, i.e. only 7 edits), % of cells:

| arm | question | new | old | both | abstain | other |
|---|---|---|---|---|---|---|
| M (BM25 v2) | direct | 92.8 | 4.3 | 0.0 | 0.0 | 2.9 |
| M | derived | 90.5 | 0.0 | 0.0 | 0.0 | 9.5 |
| N (BM25 v1+v2) | direct | 43.5 | 17.4 | 24.6 | 11.6 | 2.9 |
| N | derived | 52.4 | 14.3 | 19.0 | 0.0 | 14.3 |
| O (retrained on v2) | direct | 42.0 | 17.4 | 0.0 | 5.8 | 34.8 |
| O | derived | 57.1 | 0.0 | 4.8 | 0.0 | 38.1 |
| P (v1 + edited pairs) | direct | 56.5 | 20.3 | 1.4 | 0.0 | 21.7 |
| P | derived | 66.7 | 0.0 | 0.0 | 0.0 | 33.3 |

Controls (24 questions x 3 reps = 72 cells, % correct): M 97.2, N 97.2, O 41.7, P 29.2; memory L
v1 on the same 24 questions in experiment 2: 37.5 (J 31.9, K 15.3).

- O, retrained from scratch on v2, gives the old value in 12 of the 69 direct cells. Not a
  memory of v1, which it never saw: 8 of the 12 are a bare "No" to a yes/no question whose old
  answer was no (e47, e48, e50), the other 4 a near form of the old name or count (e45, e24).
  The 34 v2 pairs that contain an old value string do not explain them: those five edits have
  no old-string match in their own pairs.
- P5 for P: compare on the same edits. On the 7 kept edits that have both questions, P gives the
  new value on 16 of 21 direct cells and 14 of 21 derived (the 56.5 vs 66.7 above mixes 23 edits
  with 7). Predicted direction, far inside the noise.
- P6: half holds. N mixes far more than M (24.6 and 19.0 % against 0) and gives the old value
  less than P on the direct question (17.4 against 20.3), not on the derived one (14.3 against 0).
- P7: waits for Q. P loses 8 points on the controls against L v1 (29.2 against 37.5; 72 cells,
  so about 6 points of standard error).

### Experiment 3, arm Q re-run re-tied, and the verdicts (11 Dec 2026)

Eval kernel version 5: arm Q only, output head dropped so it ties to the TIES-merged embeddings
(log: "re-tied", no tied-weights warning), 276 cells, 0 errors, 2,222 calls. Final file:
`runs/exp3_eval_final.jsonl` = version 4 without Q + version 5.

| arm | question | new | old | both | abstain | other |
|---|---|---|---|---|---|---|
| Q (L v1 TIES edited) | direct | 18.8 | 43.5 | 0.0 | 4.3 | 33.3 |
| Q | derived | 14.3 | 14.3 | 0.0 | 0.0 | 71.4 |

Controls: Q 29.2 % (P 29.2, O 41.7, L v1 37.5).

- Q keeps the old value: 43.5 % of the direct cells, the most of any arm, and the new value in
  18.8 %. Likely cause, not measured: with rho 0.3 each task vector keeps its top 30 % of
  entries and the sign election goes by summed magnitude, so L v1's vector (14,781 pairs) may
  outweigh the edits' (7,667 pairs on the same articles) and the merge mostly restore L v1.
- P5: direction as predicted, not decided. On the 7 edits with both questions, new value on the
  direct vs the derived question: P 16 vs 14 of 21, Q 7 vs 3 of 21 (paired edit-level SE about
  17 and 10 points). The derived questions of these edits ask for the same value through a
  second, also edited, article, so they test retrieval through another article more than a
  conclusion that depended on the fact.
- P6: half holds (see above): N mixes, M does not; N gives the old value less than P and Q on the
  direct question (17.4 against 20.3 and 43.5), not on the derived one.
- P7: not supported. Q and P break the controls equally (21 of 72 each), 8 points under L v1
  (27 of 72); paired over the 24 control questions P loses 11 cells L had right and gains 5, Q
  loses 10 and gains 4. The paper's 11-19 points measure a different comparison.
- Main result: rebuilding the index on v2 (M) gives the new value in 64 of 69 direct cells of the
  kept edits and keeps its controls (70 of 72); the best memory update (P) gives it in 39 of 69,
  keeps the old one in 14 and drops 8 points on the controls. Over all 50 edits: M 140 of 150,
  P 73 of 150. The kept rates condition on L v1 having known the fact.

### Experiment 3, testing why Q keeps the old value (11 Dec 2026)

Behaviour, from runs already made (gate = L v1 on the same questions, gold = old value): per
question, share of reps that give the old value.

| arm | kept edits (30 q.) | r with L v1 | other edits (38 q.) | r with L v1 |
|---|---|---|---|---|
| L v1 (gate) | 77.8 | | 17.5 | |
| Q | 36.7 | 0.31 | 21.9 | 0.35 |
| P | 15.6 | 0.18 | 4.4 | 0.14 |
| O | 13.3 | 0.23 | 1.8 | -0.01 |

Q tracks L v1 more than P and O do, but keeps the old value half as often as L v1: it does not
"mostly restore L v1". The weight-space part of the hypothesis is measured on Kaggle
(`kaggle/run_kaggle_exp3_train.py` PART "R"): retrain the memory of the edits (same recipe and
seed), count over all tensors with `exp3_ties_diag.py`, and merge again with the two task
vectors equalized in norm tensor by tensor (arm R, `exp3_merge.py --equalize`), evaluated like Q.

Predictions, fixed before the run. If the hypothesis holds: (H1) L v1's task vector is larger,
norm ratio L/edits above 1.2; (H2) in the entries both keep with opposite signs, the elected sign
follows L v1 in more than 60 %; (H3) R gives the new value on the direct questions of the kept
edits clearly more often than Q (18.8 %), by more than 10 points. Check of the retrain: the merge
recomputed from it has cosine above 0.9 with the stored Q.

### Independent review of figures and conclusions (11 Dec 2026)

Codex (read-only, raw files only) recomputed every result above. The main accuracy tables
reproduce. Corrections applied in place: P5 and P7 verdicts, O's old answers, the overlap
reading, the L denominators, u15, the pair density, the step-3 total, D's parse errors. Other
points it raised, recorded here:
- e48 did produce pairs in both versions (v1 training file, probe index 3931; a v2 pair asks
  about the effect on Opus and Gemini). And the gate admitted e48 on a contestable verdict ("No,
  only for Opus" judged equal to "still unmeasured on Opus and Gemini"); rejecting it leaves 22
  kept edits.
- The binary judge can credit incompatible answers: fixed Q's "95%+" on e36d is graded correct
  against "90%+" (and coded old); five mixed N answers get binary credit; in experiment 4, K's
  u12 "no minimum threshold" is credited as an abstention (K 2 of 45, not 3).
- H's parser logged 284 parse or unknown-action errors over 174 of 240 cells.
- The E vs B500 gap (19.7 points on NarrativeQA) changes several things at once: adaptive
  queries, passage selection, number of calls and executive budget.

Weight-space measures (Kaggle PART "R", 11 Dec; `runs/exp3_train/ties_diag.json`). The memory of
the edits retrained with the same recipe (mean loss 1.405, 2 h 15 min); the TIES merge recomputed
from it has cosine 0.99999 with the stored Q, so the retrain reproduces it.
- H1 holds: norm of L v1's task vector over the edits' one = 1.38 (over all base tensors).
- H2 holds: of the entries both keep after trimming (183M of 1.54B), 21 % have opposite signs,
  and the elected sign follows L v1 in 82.6 % of those.
- The merged vector has cosine 0.80 with L v1's task vector and 0.63 with the edits' one.
- H3 holds, narrowly. Arm R (the same merge with both task vectors equalized in norm, tensor by
  tensor; eval kernel version 6, 276 cells, 0 errors, no tied-weights warning,
  `runs/exp3_eval_R.jsonl`) gives the new value on 30.4 % of the direct cells of the kept edits
  against Q's 18.8 % (+11.6, paired edit-level SE 5.8; R ahead on 6 edits, behind on 1), and the
  old value on 26.1 % against 43.5 %. Over all 50 edits: new value 43 of 150 against 24. The price
  is the controls: R 19.4 % (14 of 72) against Q's 29.2 %.
- Reading: the merge keeps the old value largely because L v1's vector is larger and wins the
  sign election; equalizing the norms moves R toward the edits and away from everything else,
  and it still updates less than fine-tuning (P, 56.5 % new).
