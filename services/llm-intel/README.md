# Topic Extractor Service

LLM-powered service for extracting topics, keywords, entities, and semantic summaries from processed articles.

## Features

- **Search Terms Extraction**: Generates 30-40 diverse searchable keywords including:
  - Short keywords (1-2 words): "AI", "Meta", "privacy"
  - Full forms + abbreviations: "AI" + "artificial intelligence"
  - Company/person names with variations
  - Synonyms and related terms
  
- **Semantic Summary Generation**: Creates 2000-3500 character summaries that:
  - Only use information from the article (no hallucination)
  - Rephrase and reword content for semantic diversity
  - Optimize for embedding and clustering algorithms
  
- **Sentiment Analysis**: Positive, negative, or neutral
- **Category Classification**: Technology, Business, Politics, Science, Health, etc.

## Architecture

```
Kafka (processed-articles) 
    ↓
Topic Extractor (Cerebras LLM)
    ↓
Kafka (enriched-articles) OR JSON file (test mode)
```

## Configuration

Environment variables (see `config.env`):

- `KAFKA_BOOTSTRAP_SERVERS`: Kafka connection
- `KAFKA_TOPIC_INPUT`: Input topic (default: `processed-articles`)
- `KAFKA_TOPIC_OUTPUT`: Output topic (default: `enriched-articles`)
- `CEREBRAS_API_KEY`: Cerebras API key for LLM
- `CEREBRAS_MODEL`: Model name (default: `gpt-oss-120b`)
- `CEREBRAS_MAX_TOKENS`: Max tokens per request (default: `4096`)
- `TEST_MODE`: Enable test mode (default: `true`)
- `TEST_LIMIT`: Number of articles to process in test mode (default: `10`)

## Local Development

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run in test mode (processes 10 articles, saves to JSON)
export $(cat config.env | grep -v '^#' | xargs)
python -m src.main

# View results
cat extracted_topics.json | python -m json.tool
```

## Docker Deployment

```bash
# Build
docker build -t topic-extractor .

# Run
docker run -e CEREBRAS_API_KEY=your-key topic-extractor
```

## Data Models

### Input: `ProcessedArticle`
- article_id, url, title, content
- author, publish_date, language
- translated_title, translated_content (if applicable)

### Output: `EnrichedArticle`
- All fields from ProcessedArticle
- **search_terms**: List of 30-40 searchable keywords
- **semantic_summary**: Long, detailed summary (2000-3500 chars)
- **sentiment**: positive/negative/neutral
- **category**: Primary category
- enrichment_timestamp, llm_model

## LLM Prompt Strategy

The service uses carefully crafted prompts to:
1. Generate diverse search terms (short + long, abbreviations + full forms)
2. Create semantic summaries without hallucination
3. Rephrase content for better clustering
4. Include keyword variations for semantic search

See `src/llm_extractor.py` for full prompt details.
