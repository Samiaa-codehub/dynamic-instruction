import asyncio
from agents import Agent,Runner,trace
from dotenv import load_dotenv
from connection import config
from pydantic import BaseModel
load_dotenv()
class PersonInfo(BaseModel):
    user_name:str
    user_info:str

    