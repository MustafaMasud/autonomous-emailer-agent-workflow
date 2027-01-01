from dotenv import load_dotenv
load_dotenv("../.env")
from fastapi import FastAPI
from typing import Literal
from datetime import datetime
from pydantic import BaseModel
from langchain_core.tools import tool
from langgraph.graph import MessagesState
from pydantic import BaseModel, Field
from email_assistant.utils import parse_email, format_email_markdown
from email_assistant.prompts import triage_system_prompt, triage_user_prompt, default_triage_instructions, default_background
from langchain.chat_models import init_chat_model
from langgraph.graph import END
from langgraph.types import Command
from email_assistant.tools.default.prompt_templates import AGENT_TOOLS_PROMPT
from email_assistant.prompts import agent_system_prompt, default_response_preferences, default_cal_preferences
from langgraph.graph import StateGraph, START, END
from email_assistant.utils import show_graph


app = FastAPI()
@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/")
def main():
    return {"message": "Hello World"}
