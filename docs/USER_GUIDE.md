# BuildVision Intelligence V0.1 User Guide

## Purpose
This release summarizes quantity-based progress variance, unresolved quality observations, IFC design-model inventory, and identifier-level as-built evidence matching. It does not infer installation from photographs.

## Quantity and quality input
Provide `work_packages` with `package_id`, `planned_quantity`, `verified_quantity`; optionally provide `observations` with `observation_id`, `severity` (low/medium/high/critical), and `resolved` boolean. Run `python -m buildvision.cli sample.json`.

## IFC inventory
Install the optional dependency with `python -m pip install -e '.[bim]'`. Use:

```python
from buildvision.ifc import extract_ifc_inventory
inventory = extract_ifc_inventory("model.ifc")
print(inventory["element_count"])
```

This extracts represented IfcProduct identifiers, types, names and property sets. A design model is not proof of completed work.

## As-built comparison
Provide design element records and GlobalIds from verified field records to `compare_as_built`. The function reports matched, missing and unexpected identifiers and a transparent completion ratio. It does not validate the authenticity or quality of field evidence; that remains a project-control responsibility.

## Tests
Install `python -m pip install -e '.[dev,bim]'`; run `pytest -q`.

## Interpretation
Progress ratio is verified quantity divided by planned quantity, capped at 1 for display; variance retains the uncapped ratio minus one. Quality counts include unresolved items only. These calculations do not certify compliance; a qualified site professional must inspect evidence and make safety decisions.
