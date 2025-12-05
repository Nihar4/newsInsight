from pydantic_settings import BaseSettings
from typing import List, Optional

class Settings(BaseSettings):
    # Kafka
    kafka_bootstrap_servers: str = "redpanda:9092"
    kafka_topic_input: str = "news.enriched"
    kafka_topic_output: str = "news.deduped"
    kafka_consumer_group: str = "embedding-dedupe-group"
    
    # Database
    db_host: str = "postgres"
    db_port: int = 5432
    db_name: str = "newsinsight"
    db_user: str = "app"
    db_password: str = "app"
    
    # Model
    huggingface_token: str = ""  # Set via HUGGINGFACE_TOKEN env var
    embedding_model_id: str = "google/embeddinggemma-300M"
    embedding_device: str = "cpu" # or "cuda" if available
    
    # Deduplication
    similarity_threshold: float = 0.85

settings = Settings()
