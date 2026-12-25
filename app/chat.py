import os
from openai import OpenAI
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
from db.database import insert_message, list_messages, list_messages_after

# Compacted history can only be read by a reasoning model (gpt-4o-mini rejects it
# with a 400), so use the same reasoning model for compacting and for chatting.
MODEL = "gpt-6-luna"

# every request is treated indepently by llm
# models are stateless
# they do not retain any memory of previous requests

#  as builder of application, manager your own state and send the state which you want model to refer

def openai_chat(message: str, conversation_id: int): 
    from db.database import get_conversation, list_messages_after
    conversation = get_conversation(conversation_id)
    print(f"having discussion under conversation_id: {conversation}")
    compacted_history = []
    if conversation["compacted_messages"] is not None and conversation["compacted_messages"] != "NULL":
        import json
        compacted_history = json.loads(conversation["compacted_messages"])
        all_messages = list_messages_after(conversation_id, conversation["last_compacted_message_id"])
    else:
        all_messages = list_messages(conversation_id)
    
    ch = [{"role": msg["role"], "content": msg["message"]} for msg in all_messages]
    print("length of conversation history:", len(str(ch)))
    compacted_ch = compacted_history + ch
    if len(str(compacted_ch)) > 1500:
        print("*********** compaction is needed")
        compaction_input = compacted_history+ch
        compacted = openai_client.responses.compact(model=MODEL, input=compaction_input)
        print(f"compaction output {compacted}")
        compacted_ch = [item.to_dict(mode="json", exclude_none=True, warnings=False)
            for item in compacted.output]
        # update this compacted messages into database
        from db.database import update_compacted_messages
        import json
        update_compacted_messages(conversation_id, json.dumps(compacted_ch), all_messages[-1]["id"])    
   
    compacted_ch.append({"role": "user", "content": message})
    
    print(f"sending message to model: {compacted_ch}")
    
    response = openai_client.responses.create(
        model=MODEL,
        instructions="you are helpful assitance to my emploees, and you are expected to respond like HR Person, any question outside of your domain, refrain to answer and politly deni that",
        input=compacted_ch
    )
    output = response.output_text
    insert_message(conversation_id, message, "user", response.usage.input_tokens)
    insert_message(conversation_id, output, "assistant",response.usage.output_tokens)
    return {"output": output, "input_tokens": response.usage.input_tokens, "output_tokens": response.usage.output_tokens}