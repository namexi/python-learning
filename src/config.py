'''
author:        hanxi <406633257@qq.com>
date:          2026-12-15 19:34:41
Copyright © YourCompanyName All rights reserved
'''
from functools import  lru_cache
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env",env_file_encoding="utf-8",env_prefix="LLM_",extra="ignore")

    # ---- 密钥：用 SecretStr 包裹，防止意外打印到日志或异常堆栈 ----
    api_key:SecretStr = Field(alias="API_KEY")
    base_url:str = 'https://open.bigmodel.cn/api/paas/v4/'
    model:str = 'GLM-4-Flash-250414'

    # ---- 流式调用的生产参数 ----
    request_timeout:float = 60.0
    max_retries:int = 2

@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()




