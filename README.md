# AI agent threat modeling

Rank agent risks by likelihood and impact, then compare estimated risk after applying controls.

**Python 3.10+ · Standard library** · Project milestone September 2026

## Run locally

From the repository directory, run

~~~sh
python threats.py
python -m unittest -v
~~~

## What to check

The retrieved-document scenario falls from 20 to 10 when estimated likelihood drops from 4 to 2. Change a residual likelihood in RISKS to compare controls. Scores express illustrative judgments.

## Data flow

```mermaid
flowchart LR
  A["Risk scenarios"] --> B["Likelihood × impact"] --> C["Ranked controls"]
```

## Validation

The first scenario drops from 20 to 10 when estimated likelihood halves.

## Design decision

Impact and probability can be confused. Keeping the two inputs separate makes the estimate easier to review.

## Next step

Add independent reviewer scores and display disagreements.

---

Standalone reconstruction using sample inputs. [Engineering portfolio](https://ryannguyen14-04.github.io/)
