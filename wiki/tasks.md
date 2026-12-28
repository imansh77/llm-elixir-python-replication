# Tasks

The original study uses nine specifications. This replication uses five of them.

| Task | Complexity | Function |
|---|---|---|
| `get_all_brands` | simple | Returns the unique, normalized brand names in a list of products |
| `get_reading_duration` | simple | Estimates the reading time of a text in minutes, at 200 words per minute |
| `validate_contact_form` | medium | Checks the required fields of a contact form and returns German error messages |
| `validate_password` | medium | Checks the length and the required character types of a password |
| `slugify` | complex | Converts a string into a URL slug, with options for separator, case, length, and ignored characters |

The complexity levels are those of the original study.

The full specification of each task is part of its prompt files, `prompts/python/<task>_impl.txt` and `prompts/python/<task>_tests.txt`. The Elixir specification it was adapted from is `prompts/elixir/<task>_spec.txt`. The matching Elixir prompts are `prompts/elixir/<task>_impl.txt` and `prompts/elixir/<task>_tests.txt`.

## Tasks left out

The product list LiveView and the product cache GenServer depend on Phoenix and on Elixir's process model. They have no close Python equivalent. The two simple tasks on average price and minimum attribute were left out to limit the workload.

## python_specs.json

`tasks/python_specs.json` is an early, structured description of two tasks, `get_all_brands` and `get_average_price`. The second was later dropped. The prompts that produced the generated code are the text files in `prompts/python/`.

## slugify_data.json

`tasks/resources/slugify_data.json` is the transliteration table for `slugify`. It maps decimal Unicode code points to replacement text and has 45,056 entries. Code points without a replacement have an empty string.

The table comes from the original study, where it is stored in Erlang term format. It was converted to JSON for this replication. The `slugify` implementations read the file at run time, so it has to be in the working directory.
