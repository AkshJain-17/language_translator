# Language Translator - Quick Start Guide

## 🚀 Getting Started (30 seconds)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Launch Desktop Application (Recommended!)

```bash
python translator.py
```

A beautiful native desktop window opens automatically! 🎉

**Features:**

- 🎨 Modern tabbed interface
- 📝 Translate tab for translations
- 🔍 Detect tab for language detection
- 📚 Languages tab showing all supported languages
- 📋 Copy to clipboard button
- ✨ Real-time translation with visual feedback

### 3. Alternative Interfaces

#### Web Interface (Legacy)

```bash
python -m src.api.app
```

Then open: http://localhost:5000

#### Command Line (CLI)

```bash
python -c "from src.core.cli import cli; cli(['translate', '-t', 'es', 'Hello'])"
```

#### REST API

#### Option C: Command Line

```bash
python -c "from src.core.cli import cli; cli(['translate', '-t', 'es', 'Hello'])"
```

## 📚 Common Tasks

### Translate to Spanish

```bash
python -c "from src.core.cli import cli; cli(['translate', '-t', 'es', 'Hello, world!'])"
```

### Detect Language

```bash
python -c "from src.core.cli import cli; cli(['detect', 'Bonjour'])"
```

### List All Languages

```bash
python -c "from src.core.cli import cli; cli(['languages'])"
```

### Run Tests

```bash
pytest                    # All tests
pytest --cov=src         # With coverage
```

## 🔧 API Endpoints

| Endpoint         | Method | Purpose                  |
| ---------------- | ------ | ------------------------ |
| `/api/translate` | POST   | Translate text           |
| `/api/detect`    | POST   | Detect language          |
| `/api/languages` | GET    | List supported languages |
| `/api/health`    | GET    | Check service status     |

## 📝 Example API Requests

### Translate

```bash
curl -X POST http://localhost:5000/api/translate \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello, world!",
    "target_language": "es",
    "source_language": "en"
  }'
```

Response:

```json
{
  "original_text": "Hello, world!",
  "translated_text": "¡Hola, mundo!",
  "source_language": "en",
  "target_language": "es"
}
```

### Detect Language

```bash
curl -X POST http://localhost:5000/api/detect \
  -H "Content-Type: application/json" \
  -d '{"text": "Bonjour"}'
```

Response:

```json
{
  "text": "Bonjour",
  "detected_language": "fr",
  "confidence": 0.9
}
```

## 🌍 Supported Languages (50 Total)

en, es, fr, de, it, pt, ru, ar, ja, ko, zh, hi, vi, id, th, tr, ur, pl, pa, mr, bn, fa, my, sw, uk, gu, te, ta, el, nl, no, sv, da, fi, ro, cs, hu, bg, sl, sr, hr, sq, lt, lv, et, is, af, zu, he, ms

## ⚙️ Configuration

Create `.env` file (optional):

```
DEBUG=True
USE_MOCK_TRANSLATOR=false
```

## 🧪 Running Tests

All 17 tests included:

```bash
python -m pytest tests -v
```

## 📱 Development with VS Code

1. Open `.vscode/launch.json` for debug configurations
2. Use Debug menu to run Flask, CLI, or Tests with breakpoints

## 🐛 Troubleshooting

**"Port 5000 already in use"**

```bash
# Use different port
export FLASK_PORT=5001
python -m src.api.app
```

**"Connection refused when testing API"**

- Make sure Flask server is running: `python -m src.api.app`
- Check it's accessible: `curl http://localhost:5000/api/health`

**"ModuleNotFoundError"**

- Ensure you've run: `pip install -r requirements.txt`

## 📖 Full Documentation

- [README.md](README.md) - Comprehensive guide
- [API_DOCS.md](API_DOCS.md) - API reference
- [.github/copilot-instructions.md](.github/copilot-instructions.md) - AI assistant guide
