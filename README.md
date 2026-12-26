# V1.0 local workbench

Python 3.11+ only for the default local workbench. Extract this source package, then run `python start.py` (Windows: start.bat; macOS/Linux: sh start.sh). The application opens http://127.0.0.1:8765 and stores data in data/workbench.sqlite3. Use `--port 8766` to run alongside another product. For a copy installation: `python start.py --install-dir /path/to/new/folder --install-only`.

The default workbench provides business calculations, JSON sample/import/edit, report display, SQLite analysis history, search/reuse/deletion and complete JSON export. Simulated examples are labeled. This release is decision support only; no validated industry accuracy is claimed. The optional Streamlit/third-party professional adapters from previous revisions remain available using `python start_advanced.py`; they are separate from the default offline distribution's acceptance scope.

## Prior development notes (optional adapters)

# BuildVision Intelligence

Construction quality and progress analysis software. V1 provides auditable quantity-based progress variance and quality-observation tracking. It does not claim automatic BIM/image understanding until those integrations are implemented and validated.

## Run
Python 3.11+: `python -m pip install -e '.[dev]' && pytest`

## V1 boundary
- Compare planned versus verified installed quantities by work package.
- Calculate transparent schedule progress variance.
- Track inspection observations, severity, evidence references, and unresolved status.
- Synthetic fixtures only; no site accuracy claims.

## Future integrations
IfcOpenShell/IFC parsing and computer-vision-assisted site evidence are candidates, subject to version-specific API checks and license review. Never copy vendor or open-source source code without satisfying its license.

## AI and registration integrity
AI agents may assist coding, test generation, and document drafting. Human review is required for construction safety decisions. Generated documents must reflect actual released functions, actual source code, test evidence, and verified ownership. Do not invent project records, dates, inspections, or BIM capabilities.
