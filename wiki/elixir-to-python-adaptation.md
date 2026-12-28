# Elixir to Python adaptation

The prompts of the original study have a system prompt, a user prompt frame, and a specification. The adaptation keeps this structure and replaces the parts that are specific to Elixir. The original prompts are in `prompts/elixir/`, the adapted ones in `prompts/python/`.

## File mapping

| Purpose | Original | Python |
|---|---|---|
| System prompt, implementation | `system_impl.txt` | `system_impl.txt` |
| User prompt, implementation | `<task>_impl.txt` | `<task>_impl.txt` |
| System prompt, tests | `system_tests.txt` | `system_tests.txt` |
| User prompt, tests | `<task>_tests.txt` | `<task>_tests.txt` |
| User prompt template, implementation | `user_impl.txt` | none |
| User prompt template, tests | `user_tests.txt` | none |
| Task specification | `<task>_spec.txt` | inside `<task>_impl.txt` and `<task>_tests.txt` |

The supplemental material of the original study contains one user prompt template for implementations, one for tests, and the task specifications. The templates have a `{spec}` placeholder. I filled it with the content of `<task>_spec.txt` to create the Elixir files `<task>_impl.txt` and `<task>_tests.txt`, so that each Python user prompt has a direct counterpart. The `{implementation}` placeholder in the test prompts is kept in both.

Two more Python system prompts exist. `system_tests_phase2.txt` is described in [Study design](study-design.md). `system_impl_pydantic.txt` differs from `system_impl.txt` in one line, which allows Pydantic. No file in this repository was generated with it.

## System prompt for implementations

- Elixir, Phoenix, and Ecto conventions became Python, PEP 8, and standard library conventions.
- The advice to let processes crash was replaced by advice on exceptions and input validation.
- The sections on user interface and security were removed, since the Python tasks are plain functions.
- The rule against unspecified external libraries was kept.

## System prompt for tests

- ExUnit became pytest. `describe` blocks became classes or descriptive function names, and `setup` blocks became fixtures.
- The original asks for all outside dependencies to be mocked with the Mock library. The Python version asks for `unittest.mock` when an implementation relies on external modules, and for no mocks when it is self-contained.
- The rules and examples for LiveView, Phoenix, and Ecto were removed.
- A setup convention was added. The implementation is saved as `implementation.py` next to the test file, and tests import the function from there.

## Specifications

The specifications keep their sections for purpose, inputs, outputs, constraints, edge cases, and examples. The main changes are:

| Task | Original | Python |
|---|---|---|
| `get_all_brands` | takes no arguments and calls an internal product module | takes the product list as an argument |
| `validate_password` | validates an Ecto changeset | takes a string or `None` and returns a tuple; Pydantic is allowed |
| `validate_contact_form` | returns `{:ok, ...}` or `{:error, ...}` | returns `("ok", ...)` or `("error", ...)` |
| `slugify` | reads the transliteration table in Erlang term format | reads the same table as JSON |

## Differences between the two prompts of a task

For `get_reading_duration`, `validate_password`, and `slugify`, the implementation prompt and the test prompt contain the same specification text. For `validate_contact_form`, only a line break differs.

For `get_all_brands`, the wording differs. The implementation prompt states that whitespace-only brands are filtered out and that surrounding whitespace is stripped. The test prompt does not state these rules. One of its examples contains a brand with a trailing space.

## Note on the Elixir prompts

The system prompts, templates, and specifications in `prompts/elixir/` were transcribed from the PDF of the supplemental material. Line breaks caused by the page width were removed, typographic quotes were changed to plain quotes and backticks, and the Python string wrapper around the test user prompt was left out. The wording is unchanged. In the `slugify` files, Chinese characters appear as `\u` escapes, as they do in the PDF.
