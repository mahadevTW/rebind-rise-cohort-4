from hashlib import new

import os

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

from chat import openai_chat

openai_api_key = os.getenv("OPENAI_API_KEY")
app = FastAPI()
openai_client = OpenAI(api_key=openai_api_key)

from fastapi.templating import Jinja2Templates
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(__file__), "templates"))


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/health")
def health():
    return {"status":"okay"}

# if conversation_id comes as -1 from UI, assume it as new conversation being started
# backed will create new conversation and while responding back it will send that newly created converdsation id
# all cfollowup messages then should come with valid conversation_id


@app.get("/chat")
def chat(message: str, conversation_id: int):
    if conversation_id == -1:
        from db.database import create_conversation
        new_conversation_id = create_conversation(message)
        conversation_id = new_conversation_id
    response = openai_chat(message, conversation_id)
    return {"response": response["output"], "conversation_id": conversation_id, "input_tokens": response["input_tokens"], "output_tokens": response["output_tokens"]}

@app.get("/conversations")
def list_conversations():
    from db.database import list_conversations
    conversations = list_conversations()
    return {"conversations": conversations}

@app.get("/messages/{conversation_id}")
def list_messages(conversation_id: int):
    from db.database import list_messages
    messages = list_messages(conversation_id)
    return {"messages": messages}

if __name__ == "__main__":
    import uvicorn
    from db.database import create_tables
    create_tables()
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)



# 1. browser-> /health
# 2. request goes to IP address and some port : 8000
# 3. uvicron is alway running and listening for incoming requests on the specified host and port
# 4. Uvicon , pickes up and passes on this request to fastapi app and ready to listen further requests
#  5. fast api accepts this request and check which endpoint and which method it is
#  6. decies which functoon to call
#  7. it executes this functions
# 8. function returns either success or failure response back to fastapi
#  9. fastapi sends this response back to uvicorn
#  10 . uviconrn sends it back to user via prev opened socket  TCP
