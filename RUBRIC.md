# Designing a useful evaluation

Write a small set of representative tasks before testing a variant. For every task, record the exact prompt, necessary context, and an objective pass/fail rule. Example: for a summary, require the correct decision, deadline, and owner, and forbid invented facts.

Run every variant against the same tasks. Record the model and settings, rotate the order where possible, and repeat runs. Independently review each output without knowing its variant when feasible. Record one row per task, variant, and run in the sample CSV format.

Report both successful and failed cases. The summary is descriptive: it does not account for unequal task difficulty or prove significance. Keep sensitive prompts and outputs private and obtain permission before sharing datasets.
