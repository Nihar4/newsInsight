# FutureFeed (NewsInsight)

**FutureFeed** is a real-time competitor intelligence platform that monitors news sources, extracts key insights using AI/LLM, and delivers actionable intelligence to your team. Built with a microservices architecture using Kafka (Redpanda), PostgreSQL, and a Next.js frontend.

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              FUTUREFEED PIPELINE                                │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌──────────────┐    ┌──────────────────────┐    ┌──────────────────────┐       │
│  │ News Fetcher │───►│  Content Processor   │───►│    LLM Intel         │       │
│  │ (RSS/APIs)   │    │  (Article Extraction)│    │  (AI Analysis)       │       │
│  └──────────────┘    └──────────────────────┘    └──────────────────────┘       │
│         │                      │                           │                    │
│         ▼                      ▼                           ▼                    │
│  ┌─────────────────────────────────────────────────────────────────────────┐    │
│  │                         KAFKA (REDPANDA)                                │    │
│  │   news.raw.fetched ──► news.cleaned ──► news.enriched ──► news.deduped  │    │
│  └─────────────────────────────────────────────────────────────────────────┘    │
│                                                                                 │
│  ┌────────────────┐    ┌────────────────────┐    ┌────────────────────┐         │
│  │ Embedding      │───►│   Event Mapper     │───►│   User-Org API     │         │
│  │ Dedupe         │    │   (DB Writer)      │    │   (FastAPI)        │         │
│  └────────────────┘    └────────────────────┘    └────────────────────┘         │
│                                                            │                    │
│                                                            ▼                    │
│                                                   ┌────────────────────┐        │
│                                                   │   Next.js Frontend │        │
│                                                   └────────────────────┘        │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- **Docker** & **Docker Compose** (v2.0+)
- **Python 3.11+** (for running content-processor locally)
- **Node.js 18+** (optional, for local frontend development)

### 1. Clone the Repository

```bash
git clone https://github.com/Nihar4/newsInsight.git
cd newsInsight
```

### 2. Start All Docker Services

```bash
# Start all services (except content-processor which runs locally)
docker compose up -d
```

### 3. Run Content Processor Locally (Terminal)

The content processor runs locally for easier development:

```bash
# Navigate to the content-processor service
cd services/content-processor

# Create virtual environment (first time only)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies (first time only)
pip install -r requirements.txt

# Run the service
./run_local.sh   # On Windows: run with the env vars manually set
```

Or manually:

```bash
export KAFKA_BOOTSTRAP_SERVERS=localhost:19092
export KAFKA_TOPIC_RAW_ARTICLES=news.raw.fetched
export KAFKA_TOPIC_PROCESSED_ARTICLES=news.cleaned
export KAFKA_CONSUMER_GROUP=content-processing-group-local
export REQUEST_TIMEOUT=30
export USER_AGENT="Mozilla/5.0 (compatible; NewsBot/1.0)"
export AUTO_TRANSLATE_NON_ENGLISH=true
export LOG_LEVEL=INFO
export DB_HOST=localhost
export DB_PORT=5432
export DB_NAME=newsinsight
export DB_USER=app
export DB_PASSWORD=app
python -m src.main
```

---

## 🌐 Access URLs & Ports

| Service | URL | Description |
|---------|-----|-------------|
| **Frontend (FutureFeed)** | http://localhost:3000 | Main web application |
| **User-Org API** | http://localhost:8001 | FastAPI backend (auth, companies, events) |
| **Kafka Console (Redpanda)** | http://localhost:8080 | Monitor Kafka topics & messages |
| **pgAdmin** | http://localhost:5050 | PostgreSQL database admin |
| **Redis Insight** | http://localhost:5540 | Redis monitoring |

### Internal Ports (Docker Network)

| Service | Port | Protocol |
|---------|------|----------|
| Redpanda (Kafka) | `9092` (internal), `19092` (external) | Kafka |
| PostgreSQL | `5432` | PostgreSQL |
| Redis | `6379` | Redis |
| Schema Registry | `18081` | REST |
| Pandaproxy | `18082` | REST |

---

## 🔑 Credentials

### pgAdmin (Database Admin)

| Field | Value |
|-------|-------|
| URL | http://localhost:5050 |
| Email | `admin@newsinsight.com` |
| Password | `admin123` |

**To connect to the database in pgAdmin:**

1. Right-click "Servers" → "Create" → "Server"
2. **General tab**:
   - Name: `NewsInsight DB`
3. **Connection tab**:
   - Host: `pg-newsinsight` (or `localhost` from outside Docker)
   - Port: `5432`
   - Database: `newsinsight`
   - Username: `app`
   - Password: `app`

### PostgreSQL (Direct Connection)

```bash
# From your terminal (localhost)
psql -h localhost -p 5432 -U app -d newsinsight
# Password: app
```

### Frontend Login

Create an account at http://localhost:3000/signup or use an existing organization invite.

---

## 📂 Project Structure

```
newsinsight/
├── docker-compose.yml          # Main Docker orchestration
├── frontend/                   # Next.js web application
│   ├── app/                    # App router pages
│   ├── components/             # React components
│   └── lib/                    # Utilities & API client
├── services/
│   ├── news-fetcher/           # RSS/API news collection
│   ├── content-processor/      # Article extraction & cleaning (RUN LOCALLY)
│   ├── llm-intel/              # AI-powered analysis
│   ├── embedding-dedupe/       # Duplicate detection via embeddings
│   ├── event-mapper/           # Maps events to companies & organizations
│   └── user-org/               # FastAPI backend (auth, CRUD)
├── infra/
│   └── db/
│       └── init/               # Database initialization scripts
└── README.md
```

---

## 🛠️ Common Commands

### Docker Operations

```bash
# Start all services
docker compose up -d

# Rebuild and start a specific service
docker compose up -d --build frontend
docker compose up -d --build user-org

# View logs for a service
docker compose logs -f frontend
docker compose logs -f llm-intel

# Stop all services
docker compose down

# Stop and remove volumes (CAUTION: deletes data)
docker compose down -v

# Restart a specific service
docker compose restart frontend
```

### Clean Restart (Reset Everything)

```bash
# Stop everything, remove volumes, rebuild
docker compose down -v
docker compose build
docker compose up -d
```

---

## 📊 Kafka Topics

| Topic | Description |
|-------|-------------|
| `news.raw.fetched` | Raw RSS feed items |
| `news.cleaned` | Extracted & cleaned article content |
| `news.enriched` | LLM-analyzed articles with insights |
| `news.deduped` | Deduplicated articles ready for storage |
| `events.created` | New events mapped to organizations |

View topics at the **Redpanda Console**: http://localhost:8080

---

## 🔧 Environment Variables

Key environment variables are set in `docker-compose.yml`. For local development, you may need:

**Content Processor (Local):**
```bash
KAFKA_BOOTSTRAP_SERVERS=localhost:19092
DB_HOST=localhost
DB_PORT=5432
DB_NAME=newsinsight
DB_USER=app
DB_PASSWORD=app
```

**User-Org Service** uses `.env` file at `services/user-org/.env`:
```
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=your-email@gmail.com
FRONTEND_URL=http://localhost:3000
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is for educational and demonstration purposes.

---

## 🐛 Troubleshooting

### Services not starting?
```bash
# Check if ports are in use
lsof -i :3000  # Frontend
lsof -i :8001  # API
lsof -i :5432  # PostgreSQL

# View Docker logs
docker compose logs -f
```

### Database connection issues?
```bash
# Ensure PostgreSQL is healthy
docker compose ps
docker compose logs postgres
```

### Kafka connection issues (for content-processor)?
Make sure you're using `localhost:19092` (external port) when running locally, not `redpanda:9092` (internal Docker network).

---

**Built with ❤️ by Nihar**
