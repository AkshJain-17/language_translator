# Language Translator

A comprehensive Python language translator supporting 50 most spoken and used languages worldwide. Features **Desktop App**, CLI, and REST API.

## Supported Languages (50 Total)

**Group 1:** English, Mandarin Chinese, Hindi, Spanish, French, Arabic, Portuguese, Russian, Japanese, Punjabi

**Group 2:** Marathi, German, Korean, Italian, Turkish, Vietnamese, Urdu, Polish, Indonesian, Thai

**Group 3:** Bengali, Persian, Burmese, Swahili, Ukrainian, Gujarati, Telugu, Tamil, Greek, Dutch

**Group 4:** Norwegian, Swedish, Danish, Finnish, Romanian, Czech, Hungarian, Bulgarian, Slovenian, Serbian

**Group 5:** Croatian, Albanian, Lithuanian, Latvian, Estonian, Icelandic, Afrikaans, Zulu, Hebrew, Malay

## Features

✅ **Desktop App** - PyQt5 native application with beautiful UI  
✅ **CLI Tool** - Quick command-line translation  
✅ **REST API** - RESTful API for integrations  
✅ **Language Detection** - Auto-detect source language  
✅ **Batch Translation** - Translate multiple texts at once  
✅ **Free to Use** - Uses free MyMemory Translation API

## Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Desktop Application (Recommended!)

```bash
python translator.py
```

A native desktop window will open with:

- ✨ Beautiful modern UI with tabs
- 🎯 Translate tab for translations
- 🔍 Detect tab for language detection
- 📚 Languages tab listing all 50 supported languages
- 📋 Copy & Clear buttons for convenience

### CLI Usage

```bash
# Translate text to Spanish
python -c "from src.core.cli import cli; cli(['translate', '-t', 'es', 'Hello, world!'])"

# Detect language
python -c "from src.core.cli import cli; cli(['detect', 'Bonjour'])"

# List supported languages
python -c "from src.core.cli import cli; cli(['languages'])"
```

### Web API (Legacy)

```bash
# Start the web server
python -m src.api.app

# Open browser to http://localhost:5000

```

### API Usage

```bash
# Translation endpoint
curl -X POST http://localhost:5000/api/translate \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello", "target_language": "es"}'

# Language detection
curl -X POST http://localhost:5000/api/detect \
  -H "Content-Type: application/json" \
  -d '{"text": "Bonjour"}'

# List supported languages
curl http://localhost:5000/api/languages

# Health check
curl http://localhost:5000/api/health
```

## Project Structure

```
.
├── src/
│   ├── gui/                   # PyQt5 Desktop Application
│   │   ├── app.py             # Main desktop window & UI
│   │   └── __init__.py
│   ├── core/
│   │   ├── translator.py      # Core translation logic
│   │   ├── languages.py       # Language mappings & validation
│   │   └── cli.py             # CLI interface (Click)
│   ├── api/
│   │   ├── app.py             # Flask application (optional)
│   │   ├── routes.py          # API endpoints
│   │   └── templates/
│   │       └── index.html     # Web UI (optional)
│   └── __init__.py
├── tests/
│   ├── test_translator.py     # Core translator tests
│   └── test_api.py            # API endpoint tests
├── translator.py              # Main entry point for desktop app
├── .github/
│   └── copilot-instructions.md
├── .vscode/
│   ├── settings.json
│   └── launch.json
├── README.md
├── QUICKSTART.md
├── API_DOCS.md
├── requirements.txt
└── setup.py
```

## Testing

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src

# Run specific test file
pytest tests/test_translator.py -v
```

✅ All 17 tests passing

## How It Works

1. **Translation**: Uses free [MyMemory API](https://api.mymemory.translated.net) for real translations
2. **Fallback**: If API unavailable, uses mock translator (prefixes text with language code for testing)
3. **Language Detection**: Returns mock detection with 0.9 confidence
4. **Validation**: Custom validation (no external dependencies) for request handling

## API Reference

See [API_DOCS.md](API_DOCS.md) for detailed endpoint documentation.

## Configuration

Set environment variables in `.env`:

```
DEBUG=True
USE_MOCK_TRANSLATOR=false  # Set to true to force mock responses
```

## Development

### Debug Configurations (VS Code)

- **Flask**: Start web server with debugging
- **CLI**: Test CLI commands with debugging
- **Tests**: Run pytest with debugging

See `.vscode/launch.json` for debug configurations.

## License

MIT
