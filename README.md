# fred-corpus

Documents, tables and reference answers for trying Fred agents and checking their behaviour.
Choose a corpus, give its source files to an agent, then compare the result with the supplied
validation cases. Start manually; automate repeatable runs when ready.

**[Build the Acme demo step by step](use-cases/collaborative-bid-process/README.md)**:
start with `acme.zip` and its four accounts, add organization and Bid documents
and assistants, then create a reusable business process and the NOVA-DOC project.
Finish by checking export and reimport. The guide names the account, files and
expected result for each step, and distinguishes known gaps from verified behaviour.

```mermaid
flowchart LR
    C["Choose a corpus"] --> F["Load sources into Fred"]
    F --> A["Ask questions"]
    A --> V["Inspect answers and tools"]
```

**[Start here: the visual guide](docs/architecture/README.md)**

| I want to... | Start with |
| --- | --- |
| Understand what this repository provides | [Context and boundaries](docs/architecture/01-context.md) |
| Try an agent with a concrete example | [First answer and corpus catalogue](docs/architecture/02-usage.md) |
| Score runs or compare prompts and skills | [Evaluation workflow](docs/architecture/03-evaluation.md) |
| Add or update a dataset | [Quality and contributions](docs/architecture/04-quality.md) |

For automated evaluation, explore the open-source
[fred-agent-evaluator](https://github.com/fred-agent/fred-agent-evaluator) companion project.
It runs separately from this data repository; its documentation owns installation and deployment.
