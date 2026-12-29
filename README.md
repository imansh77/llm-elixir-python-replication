# LLM test generation: an Elixir study replicated in Python

This repository holds the prompts, task material, and generated code of my master's thesis at the University of Rostock. The thesis replicates the following study in Python:

> Noah Leu, Julian Oertel, Regina Hebig. "Don't Bother to Use a Second LLM and Write Tests Yourself! A Study on Elixir." ESEM 2026, LIPIcs vol. 394, pp. 11:1-11:20. https://doi.org/10.4230/LIPIcs.ESEM.2026.11

The original study asks whether tests find more faults when the code and the tests come from different large language models. It works with Elixir. The replication asks the same question for Python.

## Scope

The repository covers three sets of generated code:

| Set | Generated | Models | Tasks | Implementations | Test suites |
|---|---|---|---|---|---|
| Replication | May to July 2026 | 4 | 5 | 200 | 800 |
| Extension with Claude Sonnet 5 | July 2026 | 5 | 5 | 50 | 450 |
| Phase 2, revised test prompt | August 2026 | 4 | 3 | none, reuses the replication set | 480 |

Claude Sonnet 5 was added after the replication set was complete. The extension uses the same prompts as the replication set. Phase 2 uses a revised test prompt and only the four original models, so it contains no Claude Sonnet 5 code.

That makes 250 implementations and 1,730 test suites. Every Python file under `generated/` was written by a language model and is stored exactly as it was saved during the study, including suites that are broken or cut off.

## Results

The table shows how many implementation faults the test suites found in the replication set. It counts suite executions, meaning one test suite run against one generated implementation. Suites that could not be loaded are left out.

| Tests written by | Suite executions | Found at least one fault | Mean faults found per execution |
|---|---|---|---|
| Same model as the code | 200 | 27.0% | 0.74 |
| Different model | 592 | 22.5% | 0.87 |
| Human (manual suites) | 200 | 75.0% | 3.17 |

Main findings:

- **A second model did not help.** Tests by a different model and tests by the same model showed no significant difference in the faults they found (p = 0.451, negligible effect). The original study reports the same result for Elixir.
- **Manual tests found the most faults.** Their lead over both groups of generated tests is significant (p < 0.001) with a large effect.
- **Most failures of generated tests were caused by the tests.** Of 2,263 failing test cases, 1,602 (71%) were caused by a fault in the test and 661 by a real fault in the code.
- **A newer model did not change the answer.** With Claude Sonnet 5 included, the difference between same-model and different-model tests was still not significant (p = 0.733).
- **Stricter prompt rules did not reduce the number of faulty tests.** Across the three phase 2 tasks, a suite had 2.61 faulty test cases on average, compared with 2.35 under the original prompt (p = 0.972).

The results also cover the manual suites and the generated suites for my manual implementations, which are not part of this repository. The full analysis is in the thesis.

## Layout

```
prompts/elixir/              prompts and task specifications of the original study
prompts/python/              prompts used in this replication
tasks/python_specs.json      early structured task descriptions
tasks/resources/             transliteration table for the slugify task
generated/                   generated code, one folder per set
  implementations/           replication, <model>/<task>/run_NN.py
  tests/                     replication, <test_model>/<implementation_source>/<task>/run_NN.py
  implementations_extension/ extension with Claude Sonnet 5, same structure
  tests_extension/           extension with Claude Sonnet 5, same structure
  tests_phase2/              phase 2, same structure
wiki/                        documentation
```

Start with [wiki/Home.md](wiki/Home.md). The steps for running a suite are in [wiki/reproducing.md](wiki/reproducing.md).

## Attribution

The files in `prompts/elixir/` come from the supplemental material of the original study and are the work of its authors. The per-task prompts in that folder were assembled from the authors' templates and specifications. The task specifications inside the Python prompts are adaptations of the Elixir specifications in the same folder. The transliteration table also comes from the original study.
