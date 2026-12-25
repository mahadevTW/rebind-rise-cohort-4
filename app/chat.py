import os
from openai import OpenAI
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
from db.database import insert_message, list_messages
# every request is treated indepently by llm
# models are stateless
# they do not retain any memory of previous requests

#  as builder of application, manager your own state and send the state which you want model to refer

def openai_chat(message: str, conversation_id: int): 
    print(f"having discussio under conversation_id: {conversation_id}, message: {message}")
    # append the incoming message to the conversation history
    # insert new message into existing table
    # pull all messages under the given conversation_id
    # pass it to llm
    # retrive the response from llm
    
    # retrive older messages from table
    all_messages = list_messages(conversation_id)
    ch = [{"role": msg["role"], "content": msg["message"]} for msg in all_messages]
    # append current message to conversation history
    ch.append({"role": "user", "content": message})
    # make api call open ai server [intelligence layer]
    # receive the response back and send it back to our consumer
    # print(f"request data getting sent to llm {conversation_history}", )
    response = openai_client.responses.create(
        model="gpt-4o-mini",
        instructions="you are helpful assitance to my emploees, and you are expected to respond like HR Person, any question outside of your domain, refrain to answer and politly deni that",
        input=ch
    )
    print(f"Response from LLM {response.usage}")
    print(f"Input tokens {response.usage.input_tokens}, Output tokens {response.usage.output_tokens}")
    output = response.output_text
    # append the model's response to the conversation history
    insert_message(conversation_id, message, "user", response.usage.input_tokens)
    insert_message(conversation_id, output, "assistant",response.usage.output_tokens)
    return {"output": output, "input_tokens": response.usage.input_tokens, "output_tokens": response.usage.output_tokens}