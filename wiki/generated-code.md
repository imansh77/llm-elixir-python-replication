# Generated code

Every file under `generated/` was written by a language model. The files are unedited. If a reply contained fenced code blocks, the longest block was saved. Otherwise the full reply was saved.

## Structure

Each set has its own folders.

| Folder | Set | Path below the folder |
|---|---|---|
| `generated/implementations` | Replication | `<model>/<task>/run_NN.py` |
| `generated/tests` | Replication | `<test_model>/<implementation_source>/<task>/run_NN.py` |
| `generated/implementations_extension` | Extension with Claude Sonnet 5 | `<model>/<task>/run_NN.py` |
| `generated/tests_extension` | Extension with Claude Sonnet 5 | `<test_model>/<implementation_source>/<task>/run_NN.py` |
| `generated/tests_phase2` | Phase 2 | `<test_model>/<implementation_source>/<task>/run_NN.py` |

The extension folders contain every file that involves Claude Sonnet 5, either as test model or as implementation source. The other folders contain only the four original models.

Suite `tests/A/B/<task>/run_03.py` was written by model A for `implementations/B/<task>/run_03.py`. The suites in `tests_phase2` refer to the same implementations. In `tests_extension`, the implementation is in `implementations_extension` if the source is `claude-sonnet-5`, and in `implementations` otherwise.

The study also generated suites for my manual implementations. They are not included, because the code they test is not published.

## File counts

Implementations, ten runs per model and task:

| Folder | Models | Tasks | Per model | Total |
|---|---|---|---|---|
| `implementations` | 4 | 5 | 50 | 200 |
| `implementations_extension` | 1 | 5 | 50 | 50 |

Test suites in `tests`, ten runs for each combination. The sources are the four original models.

| Test model | Sources | Per task | Tasks | Total |
|---|---|---|---|---|
| `gpt-4o-mini` | 4 | 40 | 5 | 200 |
| `gpt-4.1` | 4 | 40 | 5 | 200 |
| `llama-4-maverick` | 4 | 40 | 5 | 200 |
| `deepseek-chat` | 4 | 40 | 5 | 200 |

Test suites in `tests_extension`. The original models tested only the Claude Sonnet 5 implementations. Claude Sonnet 5 tested the implementations of all five models.

| Test model | Sources | Per task | Tasks | Total |
|---|---|---|---|---|
| `gpt-4o-mini` | 1 | 10 | 5 | 50 |
| `gpt-4.1` | 1 | 10 | 5 | 50 |
| `llama-4-maverick` | 1 | 10 | 5 | 50 |
| `deepseek-chat` | 1 | 10 | 5 | 50 |
| `claude-sonnet-5` | 5 | 50 | 5 | 250 |

Test suites in `tests_phase2`. The sources are the four original models.

| Test model | Sources | Per task | Tasks | Total |
|---|---|---|---|---|
| `gpt-4o-mini` | 4 | 40 | 3 | 120 |
| `gpt-4.1` | 4 | 40 | 3 | 120 |
| `llama-4-maverick` | 4 | 40 | 3 | 120 |
| `deepseek-chat` | 4 | 40 | 3 | 120 |

## Duplicates

The files were collected from the run folders of the study and from two export folders with 1,500 files each. The two export folders were identical, and each of their files matched a file in the run folders. These copies were dropped.

Some runs produced identical code. These files were kept, because each one is the result of a separate request. The table counts the distinct files within each folder.

| Folder | Files | Distinct files |
|---|---|---|
| `implementations` | 200 | 119 |
| `tests` | 800 | 731 |
| `implementations_extension` | 50 | 49 |
| `tests_extension` | 450 | 447 |
| `tests_phase2` | 480 | 435 |

## Broken files

Some test suites have syntax errors, for example because the reply reached the token limit and ends in the middle of a statement. They were left as they are.
