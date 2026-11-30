# hermes-worldrouter

[WorldRouter](https://www.worldrouter.ai) model-provider plugin for [Hermes Agent](https://github.com/NousResearch/hermes-agent).

Maintained by WorldRouter. WorldRouter is an OpenAI-compatible gateway: one key reaches GPT, Claude, Gemini, DeepSeek, GLM and other models, billed per token from a prepaid credit balance.

This plugin registers a `worldrouter` provider profile (alias `world-router`) so the setup wizard, key storage, `/model` picker, `hermes doctor` and `--provider worldrouter` work without editing YAML. It is two files: `plugin.yaml` and `__init__.py`. It uses only `providers.register_provider(ProviderProfile)`: no tools, hooks, middleware or core patching.

## Install

```bash
hermes plugins install worldrouter                     # from the Hermes plugin catalog, once listed
# or straight from this repo:
hermes plugins install Opgeek-1/hermes-worldrouter --enable
```

Then add your key (create one at https://www.worldrouter.ai/dashboard/api-keys):

```bash
hermes auth add worldrouter                            # or: export WORLDROUTER_API_KEY=...
hermes -z "hello" --provider worldrouter -m deepseek-v4-flash
```

| Setting | Value |
| --- | --- |
| Provider id | `worldrouter` (alias `world-router`) |
| API key env var | `WORLDROUTER_API_KEY` |
| Base URL override | `WORLDROUTER_BASE_URL` (default `https://inference-api.worldrouter.ai/v1`) |
| API mode | `chat_completions` |
| Model list | live `GET https://inference-api.worldrouter.ai/v1/models` with your key; a short fallback list is shown only when that is unreachable |
| Aux model (compression, titles) | `deepseek-v4-flash` |

Model ids are bare, for example `deepseek-v4-flash`, `claude-sonnet-5-5`, `claude-opus-5-5`, `gemini-4-neon` and `deepseek-v4-pro`. The [model list](https://www.worldrouter.ai/models) and the live catalog are the source of truth for what is available. The catalog also lists image and video models; pick a chat model with native tool calling for agent work.

Vision is left off (`supports_vision` default `False`) because input modalities differ per model.

## What this plugin does and sends (disclosure)

- **Network calls:** Hermes' normal provider traffic to `https://inference-api.worldrouter.ai/v1`: your prompts, conversation history, tool definitions and tool results. WorldRouter forwards each request to a third-party AI model provider that serves the chosen model; that provider's handling of inputs and outputs can differ per provider.
- **What WorldRouter keeps:** as described in the [Privacy Policy](https://www.worldrouter.ai/privacy-policy), WorldRouter keeps personal information, including inputs to the extent they contain personal information, only as long as reasonably necessary to provide the service and meet legal, tax and security obligations, and does not use inputs to train its own models unless it gives specific notice first.
- **Model listing:** the picker calls `GET /v1/models` with your key.
- **Billing:** models are billed per token from your prepaid WorldRouter credit balance (top-ups by card, Alipay, WeChat Pay or stablecoin; see [Top up credits](https://www.worldrouter.ai/docs)). The plugin itself makes no payments.
- **Credentials:** `WORLDROUTER_API_KEY` only, through Hermes' standard provider auth. The plugin never reads `.env`, `auth.json` or any other credential store.
- **No** background processes, self-updating code, shell commands or telemetry. Requests carry a `User-Agent: HermesAgent-worldrouter/<version>` header so WorldRouter can count usage per calling tool.

## Changes

- **0.1.0:** first release.

## Development

```bash
hermes plugins validate --install-deps .
```

## License

MIT
