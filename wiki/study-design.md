# Study design

## Research question

Do tests find more implementation faults when the code and the tests come from different models? The original study by Leu, Oertel, and Hebig asks this for Elixir. This replication asks it for Python and keeps the design of the original as far as the language allows.

## Replication set

Four models each generate ten implementations for each of five tasks. This gives 200 implementations.

Each model then writes ten test suites for every implementation source. The sources are the four models and my manual implementation. This gives 200 suites per task and 1,000 in total. The 200 suites for the manual implementations are not published, which leaves 800.

Test generation is white-box. The prompt contains the specification and the full source of the implementation under test, as in the original study. Suite `run_NN` for a generated source was written for implementation `run_NN` of that source.

## Extension with Claude Sonnet 5

The original study used Claude 3.7 Sonnet as a fifth model. It was no longer available when the main generation runs were made. The extension adds Claude Sonnet 5 with the same prompts and settings, with one change described under generation settings. It was generated on 17 July 2026, after the replication set was complete. Its data is a separate set and is not part of the replication set.

For each task it contains:

- 10 implementations by Claude Sonnet 5
- 60 suites by Claude Sonnet 5, ten for each of the four original models, itself, and the manual implementation
- 40 suites by the four original models, ten each, for the Claude Sonnet 5 implementations

This gives 50 implementations and 500 suites. Without the suites for the manual implementations, 450 suites are published.

## Phase 2: revised test prompt

Phase 2 tests whether a changed system prompt leads to better test suites. The file `system_tests_phase2.txt` contains the full text of `system_tests.txt` followed by five additional rules. The rules address error patterns seen in the replication set:

1. Import and use only the specified function.
2. Use only the standard library and pytest.
3. Assert only behavior the specification states.
4. Do not test input types the specification leaves undefined.
5. Compute every expected value.

The list above is a summary. The exact wording is in the prompt file.

Phase 2 covers `slugify`, `validate_password`, and `get_all_brands`. The implementations, user prompts, models, and settings are those of the replication set. Claude Sonnet 5 was not part of phase 2. It contains 600 suites, of which 480 are published. The other 120 were written for the manual implementations.

## Generation settings

| Setting | Value |
|---|---|
| Temperature | 0.0 |
| Top-p | 1.0 |
| Top-k | 1 |
| Token limit for implementations | 3,000 |
| Token limit for test suites | 6,000 |
| Session | new for every request |
| Access | OpenRouter API, provider chosen by OpenRouter |

Claude Sonnet 5 needed one additional setting. Its reasoning mode used up the token limit before any code was returned, so reasoning was switched off for all its requests.
