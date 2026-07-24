from openai import OpenAI
import os
import json
from dotenv import load_dotenv
from tool import tools, exceute_tool
from datetime import datetime
load_dotenv()


gemini_api_key = os.getenv("groq_api_key")
gemini_base_url = os.getenv("groq_base_url")
gemini_model = os.getenv("groq_model")

gemini_client = OpenAI(base_url= gemini_base_url, api_key=gemini_api_key)
today = datetime.now().strftime("%Y-%m-%d")
messages = [{"role": "system", "content": "You are an useful AI Assistant."}]

while True:
    user_input =  input("User > ")
    messages.append({"role": "user", "content": user_input})
    if(user_input == "exit"):
        break
    response = gemini_client.chat.completions.create(
        model=gemini_model,
        messages=messages,
        tools=tools
    )
    finish_reason  = response.choices[0].finish_reason
    msg = response.choices[0].message
    messages.append(msg)
   
    # print(messages)
    if finish_reason == "tool_calls":
        for tc in msg.tool_calls:
            # name = tc.function.name,
            # args = json.loads(tc.function.arguments)
            result = exceute_tool(tc.function.name, json.loads(tc.function.arguments))
            messages.append({"role": "tool", "tool_call_id": tc.id, "content": result})
        final_response = gemini_client.chat.completions.create(
            model=gemini_model,
            messages=messages
        )
        final_msg = final_response.choices[0].message
        messages.append(final_msg)
        print("AI > ", final_msg.content)
    else:
        print("AI > ", msg.content)
