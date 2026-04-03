# gradio-model-playground

A minimal Gradio app for interacting with a chat model through a simple web interface.

## Prerequisites

- Python 3.10+
- An OpenAI API key

## Setup

1. Create and activate a virtual environment.
2. Install dependencies.
3. Create your local `.env` file from the example.

```zsh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Then edit `.env` and set your values.

## Environment variables

- `OPENAI_API_KEY`: Your OpenAI API key.
- `OPENAI_MODEL_ID`: The model name used by `ChatOpenAI` (for example `gpt-4o-mini`).

## Run

```zsh
python3 src/simple_llm.py
```

The script asks for a terminal prompt first, then starts the Gradio app on `http://127.0.0.1:7860`.
