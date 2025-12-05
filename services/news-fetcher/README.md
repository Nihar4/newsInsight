# RSS Fetcher Service

This service fetches RSS feeds every 30 seconds and publishes raw RSS data to Kafka.

## Features

- Fetches from 45+ RSS feeds including BBC, NYTimes, TechCrunch, etc.
- Publishes raw RSS entries to `raw-rss-feeds` Kafka topic
- Handles deduplication to avoid processing same articles
- Rate limiting to be respectful to RSS providers
- HTTP state management for efficient fetching

## Quick Start

### Using Docker Compose (Recommended)

```bash
# Run with shared Kafka infrastructure
cd /path/to/newsinsight
docker-compose up --build

# Or run this service independently
cd service-rss-fetcher
docker-compose up --build
```

### Manual Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run the service
python -m src.main
```

## Configuration

Environment variables:

- `KAFKA_BOOTSTRAP_SERVERS`: Kafka broker address (default: redpanda:9092)
- `KAFKA_TOPIC`: Output topic name (default: raw-rss-feeds)
- `POLL_INTERVAL_SECONDS`: How often to fetch feeds (default: 30)
- `HTTP_TIMEOUT`: HTTP request timeout (default: 15)
- `RATE_LIMIT_DELAY`: Delay between requests (default: 1.0)

## Output Data Format

Each message published to Kafka contains:

```json
{
  "id": "unique_article_id",
  "title": "Article Title",
  "link": "https://example.com/article",
  "summary": "Article summary",
  "published": "2024-01-01T00:00:00Z",
  "updated": "2024-01-01T00:00:00Z",
  "authors": ["Author Name"],
  "tags": ["tag1", "tag2"],
  "feed_title": "Source Feed Name",
  "feed_url": "https://example.com/feed.xml",
  "fetched_at": "2024-01-01T00:00:00Z",
  "raw_entry": {
    /* Complete raw RSS entry */
  }
}
```

## Monitoring

- View Kafka topics at http://localhost:8080 (Redpanda Console)
- Check logs: `docker-compose logs rss-fetcher`
- State files are stored in `./state/` directory
