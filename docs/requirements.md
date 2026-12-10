# Requirements and traceability

| ID | Requirement | Verification |
|---|---|---|
| DISP-01 | Fictional temperature below 30 within valid range displays normal | Boundary tests |
| DISP-02 | Values from 30 through 60 display warm | Boundary tests |
| DISP-03 | Invalid types and out-of-range values display invalid | Negative tests |

This is a display-only educational model. No vehicle actuation or production safety validation is involved.

Run `pytest -q --cov=model --cov-report=term-missing --junitxml=report.xml` to produce a local test report.
