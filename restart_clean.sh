#!/bin/bash

# Stop all containers and remove volumes
# The '-v' flag is crucial: it deletes the persistent volumes for Redis, Kafka, and Postgres
echo "🛑 Stopping containers and removing all data volumes..."
docker compose down -v

# Explicitly remove the volumes just to be absolutely sure (in case of any Docker quirks)
echo "🧹 Ensuring volumes are gone..."
docker volume rm newsinsight_redis_data newsinsight_postgres_data newsinsight_redpanda-data newsinsight_redisinsight_data 2>/dev/null || true

echo "✨ Data cleared:"
echo "   - Redis cache: CLEARED"
echo "   - Kafka topics: CLEARED"
echo "   - Postgres database: CLEARED"

echo "⚠️  NOTE: When the services restart, the 'News Fetcher' will immediately run and fetch the latest news."
echo "        This means Redis will be INSTANTLY repopulated with new data."
echo "        If you see data in Redis after this script, it is NEW data, not old data."

echo "🔨 Rebuilding services..."
docker compose build

# Start the services in detached mode
echo "🚀 Starting services..."
docker compose up -d

echo "✅ System restarted successfully with a clean slate."
