# Assignment 1 submission draft

- `data/`: three gold-label JSON files (provisional, abstract-based).
- `prompts/`: zero-shot and structured-comparison prompt templates.
- `outputs/evaluation.csv`: six-row evaluation table.
- `outputs/model_outputs_summary.json`: summaries transcribed from terminal screenshots; not raw model output.
- `Assignment1_Report_DRAFT.docx`: report draft.

## Reproducibility
The experiments were run locally using Ollama and Qwen3 4B. Install Ollama from https://ollama.com/download, run `ollama pull qwen3:4b`, install Python package `ollama`, and execute the existing experiment script from the project.

## Before final submission
1. Verify open full-text PDF availability for all six papers.
2. Check exact evidence in full texts and replace abstract-only evidence with section/table/figure references.
3. Review conflict categories, especially Pair 2's ambiguous boundary.
4. Put the actual runnable `main.py` or executed notebook and raw outputs into the Git repository.
5. Check report is no more than two pages.
