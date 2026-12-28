# Models

All models were accessed through the OpenRouter API.

| Folder name | OpenRouter identifier | Provider | Used in |
|---|---|---|---|
| `gpt-4o-mini` | `openai/gpt-4o-mini` | OpenAI | all sets |
| `gpt-4.1` | `openai/gpt-4.1` | OpenAI | all sets |
| `llama-4-maverick` | `meta-llama/llama-4-maverick` | Meta | all sets |
| `deepseek-chat` | `deepseek/deepseek-chat` | DeepSeek | all sets |
| `claude-sonnet-5` | `anthropic/claude-sonnet-5` | Anthropic | extension only |

The first four models were also used in the original study. The fifth model of the original study, Claude 3.7 Sonnet, was no longer available for the main runs.

## Generation periods

The dates come from the metadata saved with each run.

| Set | Period |
|---|---|
| Replication, implementations | 20 to 28 May 2026 |
| Replication, test suites | 4 June to 7 July 2026 |
| Extension with Claude Sonnet 5 | 17 July 2026 |
| Phase 2 | 15 August 2026 |

## Hosting

OpenRouter forwards each request to a hosting provider. No provider was fixed. Requests for the same model were therefore served by different hosts, for example OpenAI and Azure for GPT-4o-mini. This can affect the output even with identical settings.
