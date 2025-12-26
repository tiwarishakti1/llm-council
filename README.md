
# LLM Council – Minimal Decision System

This project implements a minimal **LLM Council** with:
- 3 independent answer agents
- 2 non-generative judges using a rubric
- Structured Decision Object
- Safety gating
- Persistent audit log

## How to Run
```bash
pip install -r requirements.txt
python main.py
```

## Design Decision Not Automated
Final risk acceptance thresholds are intentionally left to humans to avoid false certainty.

## Output
A JSON Decision Object with confidence, risks, and citations.
