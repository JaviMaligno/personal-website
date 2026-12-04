# Experiment resources

Models, datasets and tooling worth considering for future experiments. An entry here
is a candidate, not a commitment: each one says where it could fit and what limits it.
When a resource gets used, link the experiment that used it.

## NVIDIA Nemotron 3 / 3.5 (open weights)

- **Added:** 2026-12-04 · **Status:** not used yet
- **Weights:** https://huggingface.co/collections/nvidia/nvidia-nemotron-v3
- **Recipes:** https://github.com/NVIDIA-NeMo/Nemotron (Apache-2.0). Training and
  customisation pipelines (data curation, synthetic data, SFT, PEFT/LoRA, RL, eval)
  built on Megatron-Bridge, NeMo-RL and NeMo Evaluator, plus deployment cookbooks and a
  Claude Code plugin (`nemotron-customize`). It contains no weights.

### What is in the family

Hybrid Mamba-Transformer models, mostly mixture-of-experts (total / active params):

| Model | Size | Variants |
|---|---|---|
| Nemotron-3-Nano-4B | 4B dense | BF16, FP8, GGUF |
| Nemotron-3-Nano-30B-A3B | 30B / 3B | BF16, FP8, NVFP4, Base |
| Nemotron-3-Super-120B-A12B | 120B / 12B | BF16, FP8, NVFP4, Base |
| Nemotron-3-Ultra-550B-A55B | 550B / 55B | BF16, NVFP4, Base, GenRM |
| Nemotron-3.5-Lightning-30B-A3B | 30B / 3B | BF16, NVFP4, speculative-decoding drafts |
| Nemotron-3.5-Bolt-74B-A9B / -E4B | 74B / 9B; 4B | BF16, GGUF, small-VRAM builds |
| Nemotron-3-Nano-Omni-30B-A3B | 30B / 3B | text, image, video, audio |
| Qwen3-Nemotron-235B-A22B-GenRM | 235B / 22B | reward model |

Pre- and post-training datasets are linked from the collection (17 + 64 items).

### Why it is interesting

- **Reasoning can be switched and budgeted.** The chat template accepts
  `chat_template_kwargs={"enable_thinking": true|false}` and a `low_effort` option, and
  the model card documents a client-side `reasoning_budget` that caps the thinking
  trace. This lets you sweep effort on an open-weight model you run yourself.
- **One family from small to large.** Nano, Super and Ultra share the same
  training recipe, so cost per task can be compared across sizes without changing
  vendor or tokenizer.
- **Published scores to test against.** These are Super 120B-A12B's numbers from
  its model card: MMLU-Pro 83.7, AIME25 90.2, GPQA (no tools) 79.2, LiveCodeBench 81.2,
  SWE-Bench (OpenHands) 60.5, RULER @1M 91.8. Its context goes up to 1M tokens
  (256k by default in vLLM/SGLang). Released 2026-03-11.

### Where it could fit

1. **Trained world model (world-models article, experiment B).** Nano 4B in BF16
   (~8 GB) fits on a Kaggle T4. It could replace Qwen2.5-0.5B as the terminal-response
   predictor if the 0.5B model fails the fidelity filter. It has more capacity, but
   LoRA training would be slower.
2. **Cost per accepted task ("The Bigger Model Can Be the Cheaper One").** Nano → Super
   → Ultra, each with thinking on or off, gives an open-weight size × effort grid. The
   large models do not fit on Kaggle, so they would have to go through a hosted
   provider's API.
3. **Benchmaxing follow-up (GSM1k-style variants).** These are open-weight models
   whose published benchmark scores could be compared with their scores on
   equivalent rewritten items.

### Limits

- FP8 and NVFP4 builds need Hopper/Blackwell GPUs; Kaggle T4s can run only the small
  models in BF16 or GGUF.
- Licences: recipes Apache-2.0; most weights under the NVIDIA Nemotron Open Model
  License (commercial use allowed); 3.5 Lightning and Transcribe under OpenMDW-1.1.
- GCP is not an option for compute (see project rules); GPU work goes to Kaggle.
- Benchmark figures above are vendor-reported and have not been checked by us.
