# CustomerVoice

Cluster product feedback with TF-IDF and KMeans; retain source IDs and representative messages.

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install -r requirements.txt
python -m customervoice
python -m unittest discover -s tests -v
```

`--data path.json` accepts the schema in `examples/input.json`.
`--output path.json` sets the report location (default: `results/report.json`).
Source: `customervoice/core.py`; checks: `tests/`; inputs: `examples/`.

English bag-of-words baseline, one cluster per message. No semantic encoder or multi-issue extraction. Cluster labels are keywords; an analyst should review them. Examples contain invented messages.

The checked-in report is an executed demonstration, not a real-world benchmark.
Seed: 42 where randomness is used. Python 3.12.
