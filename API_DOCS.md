# Language Translator API Documentation

## Base URL

```
http://localhost:5000/api
```

## Endpoints

### POST /translate

Translate text from source to target language.

**Request:**

```json
{
  "text": "Hello, world!",
  "target_language": "es",
  "source_language": "en"
}
```

**Response:**

```json
{
  "original_text": "Hello, world!",
  "translated_text": "¡Hola, mundo!",
  "source_language": "en",
  "target_language": "es"
}
```

### POST /detect

Detect the language of given text.

**Request:**

```json
{
  "text": "Bonjour"
}
```

**Response:**

```json
{
  "text": "Bonjour",
  "detected_language": "fr",
  "confidence": 0.95
}
```

### GET /languages

Get list of supported languages.

**Response:**

```json
{
  "languages": [
    {
      "code": "en",
      "name": "English"
    },
    {
      "code": "es",
      "name": "Spanish"
    }
  ]
}
```

## Language Codes

- `en` - English
- `es` - Spanish
- `fr` - French
- `de` - German
- `it` - Italian
- `pt` - Portuguese
- `ru` - Russian
- `ar` - Arabic
- `ja` - Japanese
- `ko` - Korean
- `zh` - Mandarin Chinese
- `hi` - Hindi
- `vi` - Vietnamese
- `id` - Indonesian
- `th` - Thai
- `tr` - Turkish
- `ur` - Urdu
- `pl` - Polish
- `pa` - Punjabi
- `mr` - Marathi

## Error Responses

### 400 Bad Request

```json
{
  "error": "Missing required field: target_language"
}
```

### 404 Not Found

```json
{
  "error": "Unsupported language: xx"
}
```

### 500 Internal Server Error

```json
{
  "error": "Translation service unavailable"
}
```
