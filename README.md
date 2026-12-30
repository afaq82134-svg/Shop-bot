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
- Reads live prices from a products table
- Asks for the customer's name on every new order
- Confirms every order before saving it
- Saves confirmed orders to Google Sheets
- Sends a Gmail alert to the shop owner
## n8n setup
1. Import the latest .json file into n8n
2. Add your own Gemini key
3. Create a products table (item, price) and select it in the products tool
4. Connect your Google account
5. Create a Google Sheet with customer and item columns and select it
6. In the Gmail tool, replace owner@example.com with your email
## Hire me
- I build AI chatbots with n8n:
- http://www.fiverr.com/s/lr79pvQ
