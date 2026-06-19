# Azure Language Detection

Detect the language of a text input using **Azure Cognitive Services – Text Analytics**, via both the REST API and the official Python SDK.

## Features

- Interactive CLI loop: type any text and get the detected language with confidence score
- Dual implementation: raw HTTP REST call and Azure SDK (`azure-ai-textanalytics`)
- Graceful error handling for API and network failures

## Prerequisites

- Python 3.8+
- An active **Azure Cognitive Services** resource (Language / Text Analytics)

> ⚠️ **Azure dependency**: all environment variable values are placeholders. Replace them with your own Azure resource credentials before running.

## Setup

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/azure-language-detection.git
cd azure-language-detection

# 2. Create and activate a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Edit .env and fill in your Azure credentials
```

## Environment Variables

| Variable               | Description                                      |
|------------------------|--------------------------------------------------|
| `COG_SERVICE_KEY`      | API key for the Azure Cognitive Services resource |
| `COG_SERVICE_ENDPOINT` | Endpoint URL (e.g. `https://<name>.cognitiveservices.azure.com/`) |

## Usage

```bash
python main.py
```

You will be prompted to enter text. Type `quit` to exit.

### Example output

```
Enter text to analyze (or quit to exit): Ciao come stai?
Analyzing: Ciao come stai?
API call successful.
dumps: { ... }
Language:  Italian
********************
Lng: Italian, (it), Score: 1.0
```

## Project Structure

```
azure-language-detection/
├── main.py          # Entry point – REST + SDK language detection
├── requirements.txt
├── .env.example     # Template for environment variables
└── .gitignore
```

## License

MIT
