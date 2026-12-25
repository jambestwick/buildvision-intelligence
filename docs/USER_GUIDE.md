# BuildVision Intelligence V0.1 User Guide

## Purpose
This release summarizes quantity-based progress variance and unresolved quality observations. It does not yet parse IFC/BIM models or infer construction progress from photographs.

## Input JSON
Provide `work_packages` with `package_id`, `planned_quantity`, `verified_quantity`; optionally provide `observations` with `observation_id`, `severity` (low/medium/high/critical), and `resolved` boolean.

```json
{"work_packages":[{"package_id":"W-01","planned_quantity":100,"verified_quantity":75}],"observations":[{"observation_id":"Q-01","severity":"high","resolved":false}]}
```

## Run
Install with `python -m pip install -e '.[dev]'`; run `python -m buildvision.cli sample.json`; run tests with `pytest -q`.

## Interpretation
Progress ratio is verified quantity divided by planned quantity, capped at 1 for display; variance retains the uncapped ratio minus one. Quality counts include unresolved items only. These calculations do not certify compliance; a qualified site professional must inspect evidence and make safety decisions.
