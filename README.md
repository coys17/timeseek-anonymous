# TimeSeek

Benchmark for evaluating when agentic LLM forecasters (autonomous systems that search the web and reason over evidence) are reliable enough to trust over prediction markets.

## Quick Start

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -e .

# Set up API keys (see below)
cp .env.example .env
# Edit .env with your API keys

# Verify setup
python cli.py check-keys

# Run benchmark with a single model
python cli.py run --model claude-opus-4.5
```

## Environment Setup

Create a `.env` file in the project root with the following API keys:

```bash
# Required for the model(s) you want to run
ANTHROPIC_API_KEY=sk-ant-...      # Claude models
OPENAI_API_KEY=sk-...             # GPT models
GOOGLE_API_KEY=...                # Gemini models
XAI_API_KEY=...                   # Grok models
OPENROUTER_API_KEY=...            # OpenRouter models (Intellect, DeepSeek, Kimi, Qwen, Trinity)

# Required for web search (agentic condition)
SERPAPI_API_KEY=...
```

You only need the API keys for the models you plan to use.

## Available Models

| Model                   | Provider   |
| ----------------------- | ---------- |
| `claude-opus-4.5`       | Anthropic  |
| `gpt-5.2`               | OpenAI     |
| `gemini-3-pro`          | Google     |
| `grok-4.1-fast`         | XAI        |
| `intellect-3`           | OpenRouter |
| `deepseek-v3.2`         | OpenRouter |
| `kimi-k2`               | OpenRouter |
| `kimi-k2.5`             | OpenRouter |
| `trinity-large-preview` | OpenRouter |
| `qwen3-235b`            | OpenRouter |

List all models: `python cli.py list-models`

## CLI Usage

### Run Benchmark

```bash
# Single model
python cli.py run --model claude-opus-4.5

# Multiple models
python cli.py run --models claude-opus-4.5 gpt-5.2

# Specific checkpoints
python cli.py run --model claude-opus-4.5 --checkpoints open_plus_1 pct_25

# Without web search (baseline condition)
python cli.py run --model claude-opus-4.5 --no-tools

# Custom output directory
python cli.py run --model claude-opus-4.5 --output ./results

# Parallel execution
python cli.py run --model claude-opus-4.5 --parallelism 4
```

### Key Options

| Option                 | Description                                                                        |
| ---------------------- | ---------------------------------------------------------------------------------- |
| `--model` / `--models` | Model(s) to evaluate                                                               |
| `--checkpoints`        | Temporal checkpoints: `open_plus_1`, `pct_25`, `pct_50`, `pct_75`, `close_minus_1` |
| `--no-tools`           | Disable web search (baseline condition)                                            |
| `--output`             | Output directory for results                                                       |
| `--parallelism`        | Number of parallel workers                                                         |
| `--categories`         | Filter by market category                                                          |
| `--verbose`            | Show detailed output                                                               |

### Other Commands

```bash
# List available models
python cli.py list-models

# Check API key configuration
python cli.py check-keys
```

## Dataset

The benchmark includes 150 prediction markets across 5 categories:

- Politics/Elections
- Sports/Entertainment
- MacroEconomics
- Science/Health/Tech
- Financial

Each market is evaluated at 5 temporal checkpoints (750 total samples per condition):

- `open_plus_1` - 1% through market lifetime
- `pct_25` - 25% through
- `pct_50` - 50% through
- `pct_75` - 75% through
- `close_minus_1` - 99% through (1 day before close)

## Output

Results are saved to the output directory as JSON files containing:

- Predictions and confidence scores
- Brier Score and Brier Skill Score (vs market baseline)
- Calibration metrics (ECE)
- Full agent trajectories (search queries, reasoning)
