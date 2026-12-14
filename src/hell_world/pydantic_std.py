"""
author:        hanxi <406633257@qq.com>
date:          2026-12-14 10:51:05
Copyright © YourCompanyName All rights reserved
"""

from pydantic import BaseModel, ConfigDict, Field, field_validator


class User(BaseModel):
    id: int
    name: str = Field(default="Jane Doe", max_length=20)

    model_config = ConfigDict(str_max_length=10)  # 配置值 也可以通过Field单独配置


class Model(BaseModel):
    model_config = ConfigDict(extra="allow")
    number: int = Field(description="用于判断偶数")

    @field_validator("number")
    @classmethod
    def is_even(cls, value: int) -> int:
        if value % 2 == 1:
            raise ValueError(f"{value} 不是偶数")
        return value


if __name__ == "__main__":
    print("调试放在这里")
