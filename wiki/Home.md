# Wiki

This wiki documents the material in the repository. It describes how the study was set up and how the files are organized. The [README](../README.md) has a short summary of the results. The full analysis is in the thesis.

| Page | Content |
|---|---|
| [Study design](study-design.md) | Research question, the three sets of generated code, generation settings |
| [Elixir to Python adaptation](elixir-to-python-adaptation.md) | What changed in the prompts and specifications |
| [Tasks](tasks.md) | The five tasks and the task files |
| [Models](models.md) | Models, identifiers, generation periods |
| [Generated code](generated-code.md) | Folder structure, file counts, duplicates |
| [Reproducing](reproducing.md) | How to generate code with the prompts and run a suite |

## Terms

- **Implementation**: a Python module generated for one task.
- **Test suite**: a pytest file generated for one specific implementation.
- **Test model**: the model that wrote the test suite.
- **Implementation source**: where the tested implementation comes from. In this repository it is always a model.
- **Run**: one of ten independent requests with the same prompt and settings.
