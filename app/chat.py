import os
from openai import OpenAI
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
# every request is treated indepently by llm
# models are stateless
# they do not retain any memory of previous requests

#  as builder of application, manager your own state and send the state which you want model to refer

conversation_history = []

def openai_chat(message: str):
    # append the incoming message to the conversation history
    conversation_history.append({"role": "user", "content": message})
    
    # make api call open ai server [intelligence layer]
    # receive the response back and send it back to our consumer
    
    print(f"request data getting sent to llm {conversation_history}", )
    
    response = openai_client.responses.create(
        model="gpt-4o-mini",
        instructions="you are helpful assitance",
        input=conversation_history
    )
    output = response.output_text
    # append the model's response to the conversation history
    conversation_history.append({"role": "assistant", "content": output})
    return output