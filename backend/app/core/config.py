from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = Field(default="dev")
    app_host: str = Field(default="0.0.0.0")
    app_port: int = Field(default=8000)
    cors_origins_raw: str = Field(default="*")

    llm_provider: str = Field(default="qwen")
    llm_model: str = Field(default="qwen-max")
    llm_api_key: str = Field(default="")
    llm_base_url: str = Field(default="")

    redis_url: str = Field(default="redis://localhost:6379/0")
    database_url: str = Field(default="sqlite:///./baoying_agent.db")

    milvus_uri: str = Field(default="http://localhost:19530")
    milvus_token: str = Field(default="")
    milvus_collection: str = Field(default="baoying_knowledge")
    embedding_model: str = Field(default="BAAI/bge-m3")

    analytics_enable: bool = Field(default=True)
    sensors_server_url: str = Field(default="")
    sensors_project: str = Field(default="baoying-agent")

    compliance_suffix: str = Field(
        default="温馨提示：保健食品不能代替药物，请咨询医师"
    )
    assistant_identity: str = Field(
        default="我是葆婴AI健康助手，由大模型驱动。"
    )

    @property
    def cors_origins(self) -> list[str]:
        if self.cors_origins_raw.strip() == "*":
            return ["*"]
        return [item.strip() for item in self.cors_origins_raw.split(",") if item.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
