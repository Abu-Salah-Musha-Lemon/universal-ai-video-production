# Behavioural evaluations

`evals.json` contains 12 prompt-based evaluation scenarios. These are manual/LLM behavioural tests, not deterministic unit tests. Use them with the reviewer checklist in the repository's `docs/reviewer-checklist.md` and score the results using `TESTING.md`.

A case passes only when the agent's response and any produced files satisfy the assertions. Do not mark a render-related assertion as passed unless the output file exists and has been inspected.
