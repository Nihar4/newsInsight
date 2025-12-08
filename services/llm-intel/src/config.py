from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List

class Settings(BaseSettings):
    # Kafka Configuration
    kafka_bootstrap_servers: str = Field(default="redpanda:9092", env="KAFKA_BOOTSTRAP_SERVERS")
    kafka_topic_input: str = Field(default="news.cleaned", env="KAFKA_TOPIC_INPUT")
    kafka_topic_output: str = Field(default="news.enriched", env="KAFKA_TOPIC_OUTPUT")
    kafka_consumer_group: str = Field(default="llm-intelligence-group", env="KAFKA_CONSUMER_GROUP")
    
    # Gemini LLM Configuration - Comma separated keys
    gemini_api_keys: List[str] = Field(default_factory=lambda: [])
    gemini_models: List[str] = Field(default=[
        "gemini-2.0-flash",
        "gemini-2.0-flash-lite",
        "gemini-1.5-flash",
    ])
    
    # Cerebras LLM Configuration - Multiple API Keys
    cerebras_api_keys: List[str] = Field(default_factory=lambda: [])
    
    # Multiple models to try
    cerebras_models: List[str] = Field(default=[
        "llama3.1-8b",
        "llama-3.3-70b",
        "gpt-oss-120b",
        "qwen-3-32b",
        "qwen-3-235b-a22b-instruct-2507",
        "zai-glm-4.6"
    ])
    
    cerebras_max_tokens: int = Field(default=4096, env="CEREBRAS_MAX_TOKENS")
    cerebras_temperature: float = Field(default=0.7, env="CEREBRAS_TEMPERATURE")

    # Database
    db_host: str = Field(default="postgres", env="DB_HOST")
    db_port: int = Field(default=5432, env="DB_PORT")
    db_name: str = Field(default="newsinsight", env="DB_NAME")
    db_user: str = Field(default="app", env="DB_USER")
    db_password: str = Field(default="app", env="DB_PASSWORD")
    
    class Config:
        env_file = ".env"
        case_sensitive = False

    def model_post_init(self, __context):
        import os
        # Load keys from environment if not already set (though Field(env=...) usually handles it, lists are tricky)
        if not self.cerebras_api_keys and os.getenv("CEREBRAS_API_KEYS"):
             self.cerebras_api_keys = [k.strip() for k in os.getenv("CEREBRAS_API_KEYS").split(",")]

        if not self.gemini_api_keys and os.getenv("GEMINI_API_KEYS"):
             self.gemini_api_keys = [k.strip() for k in os.getenv("GEMINI_API_KEYS").split(",")]

settings = Settings()
