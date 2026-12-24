import time
from google import genai
client = genai.Client()
with open("shop.txt", encoding="utf-8") as f:
    shop_info = f.read()
role = "You are a mobile shop assistant. Answer in short, simple English using only this info and the earlier chat: " + shop_info
history = ""
while True:
    question = input("Ask your question: ")
    if question == "exit":
        break
    if question == "":
        continue
    history = history + "User: " + question +"\n"
    for attempt in range(3):
        try:
            reply = client.interactions.create(
                model="gemini-3.5-flash-lite",
                system_instruction=role,
                input=history
            )
            print(reply.output_text)
            history = history + "Assistant: " + reply.output_text +"\n"
            with open("chat_log.txt", "a", encoding="utf-8") as log:
                log.write("User: " + question + "\n")
                log.write("Bot: " + reply.output_text + "\n")
            break
        except Exception as e:
            print ("Error:", e)
            time.sleep(5)