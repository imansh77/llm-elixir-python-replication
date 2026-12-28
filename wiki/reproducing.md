# Reproducing

The scripts used in the thesis are not included. This page describes the steps so that they can be repeated with standard tools.

## Run a generated suite

You need Python 3.12 and pytest. The thesis used pytest 9.0.3.

The suites import from `implementation.py`, so each run needs its own folder with the implementation, the suite, and, for `slugify`, the transliteration table. Run this from the root of the repository:

```bash
IMPLEMENTATIONS=generated/implementations
TESTS=generated/tests
TASK=slugify
TEST_MODEL=gpt-4o-mini
SOURCE=gpt-4.1
RUN=01

WORK=$(mktemp -d)
cp "$IMPLEMENTATIONS/$SOURCE/$TASK/run_$RUN.py" "$WORK/implementation.py"
cp "$TESTS/$TEST_MODEL/$SOURCE/$TASK/run_$RUN.py" "$WORK/test_$TASK.py"
cp tasks/resources/slugify_data.json "$WORK/"
(cd "$WORK" && PYTHONHASHSEED=0 python -m pytest -q "test_$TASK.py")
```

The first two variables select the set:

| Set | `IMPLEMENTATIONS` | `TESTS` |
|---|---|---|
| Replication | `generated/implementations` | `generated/tests` |
| Extension, `SOURCE=claude-sonnet-5` | `generated/implementations_extension` | `generated/tests_extension` |
| Extension, other sources | `generated/implementations` | `generated/tests_extension` |
| Phase 2 | `generated/implementations` | `generated/tests_phase2` |

Use a new folder for every run. Some `slugify` suites overwrite or delete `slugify_data.json`, which would change the outcome of later runs. The fixed hash seed keeps the order of sets the same between runs.

A failing test shows that the test and the implementation disagree. It does not show which of the two is wrong. The thesis decides this for each case with the specification and a manual implementation.

The suites and implementations are unreviewed generated code. Run them in an isolated environment.

## Generate new code

Send one request per run to `https://openrouter.ai/api/v1/chat/completions`:

```json
{
  "model": "openai/gpt-4.1",
  "messages": [
    {"role": "system", "content": "<content of the system prompt file>"},
    {"role": "user", "content": "<content of the user prompt file>"}
  ],
  "temperature": 0.0,
  "top_p": 1.0,
  "top_k": 1,
  "max_tokens": 3000
}
```

| Step | System prompt | User prompt | `max_tokens` |
|---|---|---|---|
| Implementation | `system_impl.txt` | `<task>_impl.txt` | 3000 |
| Test suite | `system_tests.txt` | `<task>_tests.txt` | 6000 |
| Test suite, phase 2 | `system_tests_phase2.txt` | `<task>_tests.txt` | 6000 |

For test suites, replace `{implementation}` in the user prompt with the full source of the implementation. For Claude Sonnet 5, add `"reasoning": {"enabled": false}`.

Save the longest fenced code block of the reply, or the full reply if there is none.

## Limits

New runs can differ from the published files. Temperature 0 did not always give identical output across runs. OpenRouter may also route requests to other hosts, and models can be changed or withdrawn. The published files are the reference for the thesis.
