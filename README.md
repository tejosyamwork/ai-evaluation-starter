# AI Evaluation Starter

A small offline starter for comparing human-reviewed AI outputs. Define a task set and a pass/fail rubric, evaluate each output consistently, and summarize the results from CSV. The tool does not call AI models, grade answers, or prove that one variant is better.

```sh
python evaluate.py sample.csv
python -m unittest -v
```

Requires Python 3.9+ and no dependencies. The sample data is fictional.

Create a CSV with `task,variant,run,passed`. Use stable task and run identifiers and `true` or `false` for reviewed results. Try the same tasks across variants, repeat runs, and record model, prompts, judging criteria, and settings separately. Small datasets and subjective grading can mislead. Do not publish private prompts, outputs, or personal data.

Issues and reproducible improvements are welcome. MIT licensed; see LICENSE.
