'''
author:        hanxi <406633257@qq.com>
date:          2026-12-15 19:47:42
Copyright © YourCompanyName All rights reserved
'''
from fastapi import FastAPI,Depends
from config import Settings,get_settings
from openai import AsyncOpenAI
from pydantic import BaseModel

app = FastAPI()

@app.get('/')
def read_root():
    return {'hello world'}

class Item(BaseModel):
    name:str
    price:str
    is_offer:bool | None
    
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

@app.put('/items/{item_id}')
def update_item(item_id:int, item:Item):
    return { "item_name": item.name, "item_id": item_id}

@app.post("chat/stream")
async def chat_stream(setting:Settings = Depends(get_settings)):
    client  = AsyncOpenAI(
        api_key=setting.api_key.get_secret_value(), # 仅在“使用点”解密
        base_url= setting.base_url
    )