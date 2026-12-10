# Offline SIL Validation

A fictional temperature display module with boundary and invalid-input tests. No vehicle control or hardware.

## Run

```sh
pip install -r requirements.txt
python -m streamlit run app.py
pytest -q
```

## Architecture

```mermaid
flowchart LR
 A[Offline sample] --> B[Analysis model]
 B --> C[Streamlit display]
 B --> D[Unit tests]
```

## Status
Initial educational baseline. Tests and dashboard execution pending verification. Advanced technologies in the repository title are not implemented yet.
