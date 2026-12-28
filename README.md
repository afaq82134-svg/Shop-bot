# Shop-bot
AI chat bot for a mobile shop, built with python and Gemini API.
## Features
- Answers from shop info in 'shop.txt'
- Remembers the conversation
- Retries when the server fails
- saves chat to 'chat_log.txt'
## How to run
1. Install: 'python -m pip install google-genai'
2. Set your API Key: 'setx
   GEMINI_API_KEY "your_key"'
3. Open a new terminal and run:
   'python shop-bot.py'
4. Type 'exit' to quit
## n8n AI Agent
- Gemini chat agent with memory
- Saves customer orders to a data table
- Reads live prices from a products table (item, price)
- To use: import the .json file into n8n and add your own Gemini key
- Create an orders table (customer, item) and a products table (item, price)
- Select each table in its matching tool
- Saves order to Google Sheets
