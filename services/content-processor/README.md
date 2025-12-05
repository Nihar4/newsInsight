# Service 2: Content Processing

## Overview

Processes raw articles with high-quality content extraction, language detection, and translation.

## Features

✅ **4-Method Content Extraction** (95%+ success rate)

1. Trafilatura (best for news)
2. Newspaper3k (general purpose)
3. Readability (Mozilla algorithm)
4. BeautifulSoup (fallback)

✅ **Language Detection & Translation**

- Auto-detect language
- Translate non-English to English
- Preserve original content

✅ **Metadata Extraction**

- Author, publish date, keywords
- Description, image URL

✅ **Async Processing**

- High throughput with aiokafka
- Optional uvloop for better performance

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt')"
```

## Usage

```bash
# Run service
python -m src.main
```

## Output Format

```json
{
  "article_id": "uuid",
  "url": "https://...",
  "title": "Article Title",
  "content": "Full article content...",
  "clean_text": "Clean text...",
  "author": "Author Name",
  "publish_date": "2024-01-10T10:00:00",
  "source": "TechCrunch",
  "language": "en",
  "translated_title": "Translated title (if not English)",
  "translated_content": "Translated content (if not English)",
  "keywords": ["keyword1", "keyword2"],
  "word_count": 450,
  "extraction_method": "trafilatura"
}
```

## Fields for Next Services

### Service 3 (Topic Classification)

Use: `get_text_for_classification()`

- Returns: English title + content (translated if needed)

### Service 4 (Embedding Generation)

Use: `get_text_for_embedding()`

- Returns: English content for better embeddings

### Service 5 (Clustering)

Use: `get_text_for_clustering()`

- Returns: Same as embedding (English content)

## Testing

```bash
# Monitor output
docker exec -it $(docker ps -q -f name=kafka) \
  kafka-console-consumer \
  --bootstrap-server localhost:9092 \
  --topic processed-articles \
  --from-beginning
```
