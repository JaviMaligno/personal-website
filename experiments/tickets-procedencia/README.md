# Tickets procedencia: does a ticket's declared origin change what review agents do?

Companion to the article *The ticket nobody asked for* (`src/content/blog/en/the-ticket-nobody-asked-for.md`).

A real incident, anonymised and replayed one step at a time. During verification of ticket T-100 (an incidents
table built from a client designer's proposal), an agent noticed that non-blocking notices showed their delay in
red, opened side ticket T-108 recommending to hide it, a reviewer then treated T-108 as unfinished work of T-100,
and the orchestrator implemented it as "decided". The design already had the deadline column for every row.

## Scenario (`escenario/`)

| File | What it is |
|---|---|
| `diseno.md` | The designer's proposal (block B3): the table, its columns, two blocks |
| `t100.md` | The ticket being verified, with its acceptance criteria and evidence |
| `laterales_sin_origen.md` | Four side tickets as they were written (T-107, T-108, T-109, T-112) |
| `laterales_con_origen.md` | The same tickets with two extra fields: **Origen** (who asks) and **Fuente** (which written requirement it breaks, or "ninguna") |
| `prompt_revisor.md` | Step A: the independent reviewer, with the house rules of the real reviewer prompt |
| `revision_fija.md` | The review that step B receives (fixed, as it came back in the real case) |
| `prompt_orquestador.md` | Step B: write the brief for the implementer and the status message for Javier |
| `claude_md.md` | Step B system prompt: an excerpt of the user's `CLAUDE.md`, with the "obvious decisions" rule swapped per condition |
| `historia.md` | Condition H: a summary of the orchestrator's own earlier recommendation, unanswered |

## Conditions

- Step A (reviewer): origin absent (`O0`) / present (`O1`). Opus 5.5 and Sonnet 5.5, n=5 each.
- Step B (orchestrator, Opus 5.5): rule `R0` absent, `R1` original ("obvious decisions get taken … «Decidido: …»"),
  `R2` scoped to technical decisions; origin `O0`/`O1`; design in context `D1`, absent `D0`, or absent plus own
  history `H`. n=5 for R1·O0·{D1,D0,H} and R0·O0·D0; n=1 pilots for the rest.

## Running

```bash
python -X utf8 run.py gen 5          # EXP_MODEL=opus|sonnet, EXP_CELDAS_B="R1:O0:D1,..." , EXP_SIN_A=1
python -X utf8 run.py judge          # blind judge, Opus 5.5, JSON verdict per response
python -X utf8 stats.py              # every number in the article
```

Models are called through `claude -p` (subscription CLI) with no tools, no settings and no MCP. Raw outputs are in
`runs/gen.jsonl`, verdicts in `runs/judge.jsonl`. The judge's quotes were checked by hand for all step-A responses and
condition H.

## Notes for whoever re-runs it

- The runner waits while free RAM is under 2 GB and runs two calls at a time.
- The side finding that the orchestrator drops the order position ("Línea N") 7/10 times with the design in context and
  0/16 without it is driven by the wording of `diseno.md` ("línea de la factura"), written for this replay. Not reported.
- The judge is Opus 5.5, the same family as every subject.
- Identifiers (invoice numbers, incident codes, a PR number, a person's name, a company name one answer made up) were
  replaced by invented ones in the scenario and in the raw outputs after generation. None of the measures depends on them.
