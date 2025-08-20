from telethon import TelegramClient, events
import asyncio
import os
from dotenv import load_dotenv
load_dotenv() 
api_id = os.getenv("API_ID")
api_hash = os.getenv("API_HASH")
bot_username = '@askplexbot'

async def main():
    response_queue = asyncio.Queue()
    client = TelegramClient('session_name', api_id, api_hash)

    print("Starting client...")
    await client.start()
    print("Client started successfully.")

    @client.on(events.NewMessage(from_users=bot_username))
    @client.on(events.MessageEdited(from_users=bot_username))
    async def universal_handler(event):
        message_text = event.message.text
        if "Thinking" in message_text and "⏳" in message_text:
            print("(Bot is processing...)")
            return   
        await response_queue.put(message_text)

    try:
        while True:
            message_to_send = input('Enter your command (or type "q" to quit): ')
            if message_to_send.lower() in ['q', 'quit', 'exit']:
                print("Exit command received. Shutting down.")
                break
            await client.send_message(bot_username, message_to_send)
            print("Message sent, waiting for the final response...")
            try:
                final_response = await asyncio.wait_for(response_queue.get(), timeout=180.0) # 3 min timeout
                print("\n✅ Final Response Received:")
                print("====================================")
                print(final_response)
                print("====================================\n")
            except asyncio.TimeoutError:
                print("\n❌ Timed out: The bot did not provide a final answer in time.\n")

    finally:
        if client.is_connected():
            print("Disconnecting client...")
            await client.disconnect()
            print("Client disconnected.")

if __name__ == '__main__':
    asyncio.run(main())