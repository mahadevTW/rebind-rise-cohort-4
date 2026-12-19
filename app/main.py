from fastapi import FastAPI
from openai import OpenAI
from chat import openai_chat
import os
# set environment variable from .env file
from dotenv import load_dotenv
load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")
app = FastAPI()
openai_client = OpenAI(api_key=openai_api_key)

@app.get("/health")
def health():
    return {"status":"okay"}

@app.get("/chat")
def chat(message: str):
    response = openai_chat(message)
    return {"reponse": response}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000)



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
