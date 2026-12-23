# 1. Context and boundaries

`fred-corpus` supplies reusable inputs and reference answers. Fred makes the sources available
to an agent. The optional evaluator runs questions and helps inspect the results.

```mermaid
flowchart TB
    subgraph repo["fred-corpus"]
        S["Source documents and tables"]
        D["Dataset: questions + reference answers"]
    end
    subgraph fred["Your Fred space"]
        K["Library / Wiki"]
        A["Agent and enabled tools"]
    end
    E["fred-agent-evaluator"]
    R["Answers, traces and scores"]
    S -->|"Ingest / publish"| K
    K -->|"Authorized access"| A
    D -->|"Import"| E
    E -->|"Question only"| A
    A -->|"Answer + execution trace"| E
    E --> R
```

**Reference answers stay outside the tested agent's access.** Loading the whole repository
would leak the answer keys and invalidate the exercise.

## Where each file belongs

| Location | Purpose | What to do with it |
| --- | --- | --- |
| `corpora/<name>/source/` | Evidence the agent must use | Ingest into a Fred library |
| `corpora/<name>/wiki/` | Native Wiki evidence, when supplied | Publish separately following the corpus README |
| `corpora/<name>/validation/` | Questions, reference answers and ground truth | Give to the evaluator or reviewer only |
| `corpora/<name>/templates/` | Input templates for artifact creation | Hand to the agent when the scenario requires them |
| `corpora/<name>/demo/` | Presenter scripts | Keep outside the agent's knowledge |
| [`prompts/`](../../prompts/) | Reusable instructions | Apply deliberately to the chosen agent |
| [`acme/`](../../acme/README.md) | Complete organization, team and project journey | Follow its single setup guide; import only the named `documents/` or `wiki/` directory |
| `acme/**/agents/` and `acme/**/processes/` | Assistant instructions and process prompt | Apply through the relevant editor, not as knowledge |
| `acme/validation/` | Manual rubric, datasets, evidence and evaluation variants | Give to the evaluator or reviewer only |

The same corpus can serve any team. The deployed Fred space determines access; this repository
contains no team credentials or deployment configuration. Reading files locally needs no Fred
instance. Asking an agent requires a configured Fred instance and model access.

[Guide](README.md) · [Next: try a corpus](02-usage.md)
