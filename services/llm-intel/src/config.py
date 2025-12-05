from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List

class Settings(BaseSettings):
    # Kafka Configuration
    kafka_bootstrap_servers: str = Field(default="redpanda:9092", env="KAFKA_BOOTSTRAP_SERVERS")
    kafka_topic_input: str = Field(default="news.cleaned", env="KAFKA_TOPIC_INPUT")
    kafka_topic_output: str = Field(default="news.enriched", env="KAFKA_TOPIC_OUTPUT")
    kafka_consumer_group: str = Field(default="llm-intelligence-group", env="KAFKA_CONSUMER_GROUP")
    
    # Gemini LLM Configuration
    gemini_api_keys: List[str] = Field(default=[
        "AIzaSyCD1jQSeyZ97l1dak7cmP8H2AxnqX5o8yI",
        "AIzaSyBKWT8XDB_qJnfD4FSvC7C69oOxZxEGBt8",
        "AIzaSyAxZ2tCN13KVG3sV7GMd82bwHyBtoY3FAk",
        "AIzaSyBFm7bXlDmu3Bw7vfQX5pM6fZOYEjUV5J4",
        "AIzaSyCFd438qCjEsG-c4uLN-S8-Ag7Z7yg_kko",
        "AIzaSyB1mfq7GEn_Uwn5UjD4Qa-hMXp-ndBiak8",
        "AIzaSyAtltGUljln0ZbNMEi9JiFPW4y7WOBgB7w"
    ])
    gemini_models: List[str] = Field(default=[
        "gemini-2.5-pro",
        "gemini-2.5-flash",
        "gemini-2.5-flash-lite",
        "gemini-2.0-flash",
    ])
    
    # Cerebras LLM Configuration - Multiple API Keys
    cerebras_api_keys: List[str] = Field(default=[
        "csk_wkyy3jxp5tfmxwp4wrthk2n8fm6yetmh3fxp9mxtdrp2jf32",
        "csk-v6yjhr423f6pcy35cprwf9e5c6nftf3dprtmdx5hn5j32yk3",
        "csk_dhce9dfk2y66cx3v99dftx8f3yej4c3dnfpjhcrm6jm284xw",
        "csk_hn63fcmmmtxerhveepxx6mn58pyfchd3nwh96xtcpddnwhrx",
        "csk_c5nkmd95dk94p3ry4ypmd4x8h2yh4jrrckpky5rvjv2xft85",
        "csk_2hchxvp43n6y5nt6jvpcnx6jmexxwwyxdn6twdmdnktjtwvh",
        "csk_kfn66r6yp8vk9kk9v458w3862rdryhmxrdn356xx98p5kdjx"
    ])
    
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

settings = Settings()
