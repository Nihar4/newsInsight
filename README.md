# 🚀 FutureFeed - Enterprise Competitor Intelligence Platform

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![Next.js](https://img.shields.io/badge/Next.js-15-black.svg)](https://nextjs.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com)
[![Docker](https://img.shields.io/badge/Docker-Compose-blue.svg)](https://docker.com)
[![Kafka](https://img.shields.io/badge/Kafka-Redpanda-red.svg)](https://redpanda.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🎥 Demo Video

[![FutureFeed Demo](https://img.youtube.com/vi/8be_F-TpQic/0.jpg)](https://www.youtube.com/watch?v=8be_F-TpQic)

**▶️ [Watch the Full Demo on YouTube](https://www.youtube.com/watch?v=8be_F-TpQic)**

---

**FutureFeed** is a real-time competitor intelligence platform that monitors news sources, extracts key insights using AI/LLM, and delivers actionable intelligence to your team. Built with a microservices architecture using Kafka (Redpanda), PostgreSQL, and a Next.js frontend.

## 📋 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Technology Stack](#-technology-stack)
- [Quick Start](#-quick-start)
- [Services](#-services)
- [API Documentation](#-api-documentation)
- [Testing](#-testing)
- [Project Structure](#-project-structure)
- [Configuration](#-configuration)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)

---

## ✨ Features

### Core Features
| Feature | Description |
|---------|-------------|
| **Real-Time News Monitoring** | Continuously polls RSS feeds and news APIs for competitor updates |
| **AI-Powered Analysis** | Uses LLMs (Llama 3, Gemini) to extract events, entities, and sentiments |
| **Smart Deduplication** | Vector embeddings detect semantically similar articles |
| **Multi-Tenant Organizations** | Support for multiple teams with role-based access control |
| **Email Notifications** | Instant alerts when competitor events are detected |
| **Task Management** | Create actionable tasks from intelligence insights |

### Additional Features (Bonus)
| Feature | Description |
|---------|-------------|
| **Glassmorphism UI** | Modern, stunning interface with blur effects and gradients |
| **Company Logo Integration** | Automatic company logo fetching via img.logo.dev |
| **Multi-Provider LLM** | Fallback between Cerebras and Gemini for reliability |
| **JWT Authentication** | Secure stateless authentication with 24-hour tokens |
| **Invitation System** | Email-based team member invitations with secure tokens |

---

## 🏗️ Architecture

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

---

## 🔧 Technology Stack

### Backend
- **Python 3.11+** - Core processing services
- **FastAPI** - High-performance REST API
- **SQLAlchemy 2.0** - Async ORM for PostgreSQL
- **Pydantic** - Data validation and settings management
- **bcrypt** - Password hashing
- **python-jose** - JWT token handling

### Frontend
- **Next.js 15** - React framework with App Router
- **TypeScript** - Type-safe JavaScript
- **Tailwind CSS** - Utility-first styling
- **Heroicons** - SVG icons

### Infrastructure
- **Docker & Docker Compose** - Containerization
- **Redpanda (Kafka)** - Event streaming
- **PostgreSQL 15** - Primary database with pgvector
- **Redis 7** - Caching and sessions

### AI/ML
- **Cerebras Cloud** - LLM inference (Llama 3.1)
- **Google Gemini** - Fallback LLM
- **Sentence Transformers** - Vector embeddings
- **HuggingFace** - Model hosting

---

## 🚀 Quick Start

### Prerequisites

- **Docker** & **Docker Compose** (v2.0+)
- **Python 3.11+** (for content-processor)
- **Git**

### One-Command Setup

```bash
# Clone the repository
git clone https://github.com/Nihar4/newsInsight.git
cd newsInsight

# Copy environment file
cp .env.example .env

# Start all Docker services
docker compose up -d

# Verify services are running
docker compose ps
```

### Access the Application

| Service | URL |
|---------|-----|
| **Frontend** | http://localhost:3000 |
| **API Docs** | http://localhost:8001/docs |
| **Kafka Console** | http://localhost:8080 |
| **pgAdmin** | http://localhost:5050 |

---

## 📦 Services

Each service has its own README with detailed documentation:

| Service | Description | Docs |
|---------|-------------|------|
| **News Fetcher** | Polls RSS feeds and discovers articles | [README](services/news-fetcher/README.md) |
| **Content Processor** | Downloads and extracts article text | [README](services/content-processor/README.md) |
| **LLM Intelligence** | AI-powered event extraction | [README](services/llm-intel/README.md) |
| **Embedding Dedupe** | Semantic deduplication | [README](services/embedding-dedupe/README.md) |
| **Event Mapper** | Persists events to database | [README](services/event-mapper/README.md) |
| **User-Org Service** | REST API, authentication, email | [README](services/user-org/README.md) |

---

## 📚 API Documentation

### Authentication Endpoints

```http
POST /auth/signup
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword",
  "name": "John Doe",
  "org_name": "My Company"
}
```

```http
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword"
}
```

### Organization Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/org/{id}` | Get organization details |
| GET | `/org/{id}/members` | List members |
| POST | `/org/{id}/invite` | Invite member via email |
| GET | `/org/{id}/companies` | List tracked companies |
| POST | `/org/{id}/companies` | Add company to track |

### Events & Tasks Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/org/{id}/events` | List detected events |
| GET | `/org/{id}/tasks` | List tasks |
| POST | `/org/{id}/tasks` | Create task |
| PUT | `/tasks/{id}` | Update task |

**Full API documentation available at:** http://localhost:8001/docs

---

## 🧪 Testing

See [TESTING.md](TESTING.md) for detailed testing documentation.

### Running Tests

```bash
# Navigate to user-org service
cd services/user-org

# Install test dependencies
pip install pytest pytest-asyncio httpx python-jose bcrypt

# Run all tests
python -m pytest tests/test_standalone.py -v
```

### Test Results

```
=================== 21 passed in 1.20s ===================
```

| Test Category | Tests | Status |
|---------------|-------|--------|
| Environment Configuration | 5 | ✅ PASSED |
| Password Security | 4 | ✅ PASSED |
| JWT Tokens | 3 | ✅ PASSED |
| Email Validation | 2 | ✅ PASSED |
| UUID Generation | 2 | ✅ PASSED |
| DateTime Handling | 2 | ✅ PASSED |
| File Structure | 3 | ✅ PASSED |

---

## 📂 Project Structure

```
newsinsight/
├── docker-compose.yml          # Docker orchestration
├── .env.example                # Environment template
├── README.md                   # This file
├── FEATURES.md                 # Feature documentation
├── TESTING.md                  # Testing documentation
│
├── frontend/                   # Next.js application
│   ├── app/                    # App Router pages
│   ├── components/             # React components
│   └── lib/                    # Utilities
│
├── services/
│   ├── news-fetcher/           # RSS ingestion service
│   ├── content-processor/      # Article extraction (LOCAL)
│   ├── llm-intel/              # AI analysis service
│   ├── embedding-dedupe/       # Deduplication service
│   ├── event-mapper/           # Database writer
│   └── user-org/               # FastAPI backend
│       └── tests/              # Test suite
│
├── db/
│   └── migrations/             # SQL migrations
│
└── infra/
    └── db/
        └── init/               # DB init scripts
```

---

## ⚙️ Configuration

### Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
# Database
POSTGRES_PASSWORD=your_secure_password

# JWT
SECRET_KEY=your_jwt_secret

# Email (Gmail)
SMTP_PASSWORD=your_gmail_app_password

# AI APIs
CEREBRAS_API_KEYS=key1,key2,key3
GEMINI_API_KEYS=key1,key2,key3
HUGGINGFACE_TOKEN=your_hf_token
```

### Kafka Topics

| Topic | Description |
|-------|-------------|
| `news.raw.fetched` | Raw RSS entries |
| `news.cleaned` | Extracted article text |
| `news.enriched` | LLM-analyzed content |
| `news.deduped` | Unique articles |
| `events.created` | Final events |

---

## 🐛 Troubleshooting

### Services Not Starting

```bash
docker compose ps
docker compose logs -f <service-name>
```

### Port Conflicts

```bash
lsof -i :3000  # Frontend
lsof -i :8001  # API
lsof -i :5432  # PostgreSQL
```

### Kafka Connection (Content Processor)

When running locally, use `localhost:19092` (NOT `redpanda:9092`):

```bash
export KAFKA_BOOTSTRAP_SERVERS=localhost:19092
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License.

---

## 👨‍💻 Authors

| Name | SJSU ID |
|------|---------|
| **Nihar Patel** | 019158958 |
| **Kalhar Mayurbhai Patel** | 019140511 |
| **Deep Bharatbhai Dhaduk** | 018317078 |

- GitHub: [@Nihar4](https://github.com/Nihar4)
- Project: [FutureFeed](https://github.com/Nihar4/FutureFeed)
