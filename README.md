# Email Generation Agent

A FastAPI-based email generation application powered by LangChain, LangGraph, and Groq. It generates, validates, and regenerates professional emails through an interactive browser interface and REST API.

## Features

- Generate polished emails from a natural-language request
- Validate generated emails for clarity and professionalism
- Regenerate emails using user feedback or validation recommendations
- Interactive web demo served through FastAPI
- Structured request and response validation with Pydantic
- Configurable Groq model and API credentials

## Technology Stack

- Python
- FastAPI
- Uvicorn
- LangChain
- LangGraph
- Groq
- Pydantic
- Pydantic Settings

## Project Structure

```text
app/
├── agent/
│   ├── edges/       # Workflow routing logic
│   ├── graph/       # LangGraph workflow definition
│   ├── nodes/       # Generate, validate, and regenerate nodes
│   └── state/       # Shared workflow state
├── api/routes.py    # REST API endpoints
├── config/settings.py
├── llm/models.py    # Groq model configuration
└── main.py          # FastAPI application entry point

models/              # Prompt and API schemas
prompts/             # LangChain prompt templates
skills/              # Markdown skill instructions and loader
ui/                  # Interactive browser demo
requirements.txt
.env                 # Local secrets (not committed)
```

## Prerequisites

- Python 3.10 or newer
- A Groq API key
- Git

## Installation

Clone the repository and enter the project directory:

```bash
git clone <repository-url>
cd Email-Generator
```

Create and activate a virtual environment.

### Windows Git Bash

```bash
python -m venv venv
source venv/Scripts/activate
```

### Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

`OPENAI_API_KEY` and `OPENAI_MODEL` are also accepted for compatibility, but `GROQ_API_KEY` and `GROQ_MODEL` are recommended.

Never commit `.env` or expose API keys in source code or screenshots.

## Running the Application

Start the FastAPI development server:

```bash
python -m uvicorn app.main:app --reload
```

Open:

- Demo: http://127.0.0.1:8000/
- Swagger documentation: http://127.0.0.1:8000/docs
- ReDoc documentation: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/generate-email` | Generate and validate a new email |
| POST | `/api/regenerate-email` | Improve an existing email using feedback |
| POST | `/api/validate-email` | Validate an email independently |

Example generation request:

```bash
curl -X POST "http://127.0.0.1:8000/api/generate-email" \
  -H "Content-Type: application/json" \
  -d '{"user_request":"Write a professional email requesting a project deadline extension."}'
```

## Workflow

1. The workflow receives a request and an optional existing email.
2. It chooses generation or regeneration as the starting node.
3. The selected skill instructions are combined with the prompt template.
4. The generated email is validated.
5. The workflow may regenerate it up to the configured retry limit.

## Development

Check dependency consistency:

```bash
python -m pip check
```

Verify the application imports:

```bash
python -c "from app.main import app; print(app.title)"
```

## Security

- Keep `.env` out of version control.
- Rotate API keys that are accidentally exposed.
- Restrict production API keys and network access appropriately.
- Use a secrets manager for deployed environments.

## License

Add a license for the project before publishing it publicly.
