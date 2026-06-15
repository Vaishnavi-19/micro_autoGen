# micro-autogen

`micro-autogen` is a small Python demo that combines a local SQLite ticket database with a model-generated airline joke.

The script seeds a few round-trip fares, looks up the selected city, and asks an OpenAI chat model to write a short joke that includes the destination and price. If the model call fails, the program falls back to a plain text message so it still runs cleanly.

## What it does

- Recreates a local `tickets.db` database on each run.
- Seeds sample fares for London, Paris, Rome, Madrid, Barcelona, and Berlin.
- Uses a chat model to generate a humorous airline line for each city.
- Prints a fallback message if the model is unavailable.

## Requirements

- Python 3.14 or newer
- An OpenAI API key in your environment

## Setup

Create a `.env` file in the project root if you want to store local settings:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

The model name is optional. If you do not set it, the app defaults to `gpt-4o-mini`.

## Run

```bash
python main.py
```

## Project files

- `main.py` contains the database setup, fare lookup, and joke generation.
- `tickets.db` is created automatically at runtime.
- `pyproject.toml` defines the project metadata.

## Notes

- The current script focuses on a simple airline joke demo rather than a full AutoGen agent workflow.
- Because the database is rebuilt on startup, any previous `tickets.db` contents are removed each time the program runs.
