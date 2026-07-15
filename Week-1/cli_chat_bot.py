from openai import OpenAI
from  dotenv import load_dotenv
import os


load_dotenv()
groq_api_key = os.getenv("groq_api_key") 
groq_base_url = os.getenv("groq_base_url")
groq_model = os.getenv("groq_model")  
groq_client = OpenAI(api_key=groq_api_key, base_url=groq_base_url)
conversations = []
def cli_chat_bot():
    while True:
        user_input = input("You: ")
        if(user_input.lower() == "exit"):
            print("Exiting the chat bot. Goodbye!")
            break
        conversations.append({"role": "user", "content": user_input})

        response = groq_client.chat.completions.create(
            model=groq_model,
            messages=conversations
        )

        bot_response = response.choices[0].message.content
        print(f"AI : {bot_response}")

        conversations.append({"role": "assistant", "content": bot_response})


if __name__ == "__main__":
    cli_chat_bot()
    

