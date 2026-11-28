# 3. Evaluate and compare

[fred-agent-evaluator](https://github.com/fred-agent/fred-agent-evaluator) is the open-source
companion for repeatable runs, scores and execution evidence. Follow its installation documentation
for a version compatible with your Fred deployment. On Weaver, it must be deployed, registered
and authorized for the organization; cloning `fred-corpus` does not install it.

## Run an evaluation

```mermaid
sequenceDiagram
    actor User as Reviewer
    participant Eval as Evaluator
    participant Agent as Fred agent
    participant Tools as Tools
    participant Judge as Judge
    User->>Eval: Dataset + run settings
    loop Each independent case
        Eval->>Agent: Question only
        Agent->>Tools: Retrieve or calculate
        Tools-->>Agent: Evidence
        Agent-->>Eval: Answer + trace
        Eval->>Judge: Question + answer<br/>Reference + retrieval context
        Judge-->>Eval: Scores + explanations
    end
    Eval-->>User: Results + retained traces
```

1. Load the corpus in Fred using [the usage guide](02-usage.md). Check the evaluated agent's
   access; a library selected in another chat is not proof of access during evaluation.
2. In the evaluator, import the corpus's dataset JSON, keeping its name and version. Use an
   account permitted to manage evaluation corpora and run evaluations in that space.
3. Select the agent and an offered model. Choose criteria and thresholds, then start the run.
4. Inspect case results and export the report before changing the agent. Re-uploading the same
   name/version is rejected; reuse the existing evaluation for another run.

## Decide what success means

| Question | Evidence to inspect |
| --- | --- |
| Is the answer correct? | Compare with `expected_output`, including scope, dates and qualifications |
| Did it use the right tools? | Actual tool calls, arguments and returned evidence in the trace |
| Are citations supported? | Cited passages and source identity, not just the presence of citation markers |
| Did a skill produce a real deliverable? | Saved files and subsequent reads; use the [tender rubric](../../use-cases/reliable-tender-work-completion/EVALUATION.md) |

A starting custom criterion is **Reference answer correctness**, with parameters `INPUT`,
`ACTUAL_OUTPUT`, `EXPECTED_OUTPUT` and threshold `0.8` (calibrate against manual review):

> Compare the answer with the reference for the requested scope and date. Require the material
> facts, calculations and qualifications. Accept equivalent wording and justified rounding.
> Penalize contradictions, invented facts and turning plans into completed actions.
> When the reference identifies missing information, require explicit abstention.

`answer_relevancy` measures relevance. Faithfulness and contextual metrics require usable retrieval
context; contextual precision/recall assess retrieved evidence against the reference. These scores
do not establish correct tool selection. Review abstention cases manually.

The currently inspected evaluator retains tool traces but does **not** pass tool calls to its
judge or accept per-case `expected_tools`. A completed run or a high answer score is not proof
of correct tool use. For a concrete selection check, `industry-12`/`13` need the procurement SOP;
`industry-7` needs table joins; `industry-14` combines tables, CSV and procedures.

## Compare prompts or skills

```mermaid
flowchart LR
    D["Same dataset and source revisions"] --> A["Run A: baseline"]
    D --> B["Run B: one prompt or skill change"]
    A --> C["Compare cases, traces and artifacts"]
    B --> C
```

Keep model, reasoning effort, tools, permissions, criteria and thresholds fixed. Retain the prompt
or skill revision with each report and repeat runs to assess variability. Apply the variant to the
target agent: the dataset importer does not install skills or configure prompts. For file-producing
skills, follow the [complete tender scenario](../../use-cases/reliable-tender-work-completion/README.md);
the three-case tender JSON checks answers only.

[Previous: usage](02-usage.md) · [Guide](README.md) · [Next: quality](04-quality.md)
