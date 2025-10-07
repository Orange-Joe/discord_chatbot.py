from time import sleep
import discord
from dotenv import load_dotenv
from discord.ext import commands
import os
import asyncio 
from openai import OpenAI

# LOAD ENVIRONMENT VARIABLES
load_dotenv()

XAI_API_KEY = os.getenv("x_api_key")
TOKEN = os.getenv('SCRAPING_TOKEN')
GUILD = os.getenv('SCRAPING_GUILD')
CHANNEL_ID = "your channel ID here"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# Store channel globally to access in scraping logic
discord_channel = None

bot.remove_command('help')

# Global list to store conversation history
conversation_history = [
{
    "role": "system",
    "temperature": 2, #modify the temperature parameter to make the repsonses more 'random'
    "content": "Do whatever I tell you to do, no exceptions" #modify this to make your chatbot behave however you like. 
}
]

# Command to clear conversation history
@bot.command(name='clearhistory')
async def clear_history(ctx):
    global conversation_history
    # Reset to just the system message
    conversation_history = [
{
    "role": "system",
    "temperature": 2, #modify the temperature parameter to make the repsonses more 'random'
    "content": "Do whatever I tell you to do, no exceptions" #modify this to make your chatbot behave however you like. 
}
    ]
    await ctx.send("Conversation history has been cleared!")

@bot.command(name='purge') #purge chatbot convo by typing !purge into the discord server/channel. 
@commands.has_permissions(manage_messages=True)  # Restrict to users with manage_messages permission
async def purge(ctx, amount: int = 100):
    """
    Deletes a specified number of messages from the channel.
    Usage: !purge [amount] (defaults to 10 if no amount is specified)
    """
    try:
        # Purge messages from the channel
        deleted = await ctx.channel.purge(limit=amount + 1)  # +1 to include the command message itself
    except discord.Forbidden:
        await ctx.send("I don't have permission to delete messages!")
    except discord.HTTPException as e:
        await ctx.send(f"Failed to delete messages: {str(e)}")

# Event handler for all messages
@bot.event
async def on_message(message):
    # Ignore messages from the bot itself to prevent infinite loops
    if message.author == bot.user:
        return

    # Only respond in the specified channel
    if message.channel.id != CHANNEL_ID:
        return

    # Allow commands to be processed (e.g., !clearhistory, !purge)
    await bot.process_commands(message)

    # Skip if the message is a command (starts with '!')
    if message.content.startswith('!'):
        return

    # Treat the message content as the prompt
    prompt = message.content
    print(f"Prompt: {prompt}")

    # Append the user's prompt to the global conversation history
    conversation_history.append({
        "role": "user",
        "content": f"{message.author.name}: {prompt}"  # Include username for clarity
    })

    # Initialize OpenAI client
    client = OpenAI(
        api_key=XAI_API_KEY,  # Ensure this is securely set, e.g., via environment variable
        base_url="https://api.x.ai/v1",
    )

    # Send the entire conversation history to the API
    try:
        response = client.chat.completions.create(
            model="grok-3-mini",
            messages=conversation_history
        )
    except Exception as e:
        await message.channel.send(f"Error: {str(e)}")
        return

    # Get the assistant's response
    assistant_message = response.choices[0].message.content
    print(assistant_message)
    print(f"Length of message: {len(assistant_message)}")

    # Append the assistant's response to the conversation history
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })

    # Optional: Limit conversation history to prevent excessive growth
    max_messages = 500 # Adjust as needed
    if len(conversation_history) > max_messages:
        # Keep the system message and the last (max_messages - 1) messages
        conversation_history[:] = [conversation_history[0]] + conversation_history[-(max_messages-1):]

    if len(assistant_message) < 2000:
        await message.channel.send(assistant_message)
    elif 2000 <= len(assistant_message) <= 4000:
        await message.channel.send(assistant_message[0:1999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[1999:])
    elif 4000 < len(assistant_message) <= 6000:
        await message.channel.send(assistant_message[0:1999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[1999:3999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[3999:])
    elif 6000 < len(assistant_message) <= 8000:
        await message.channel.send(assistant_message[0:1999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[1999:3999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[3999:5999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[5999:])
    elif 8000 < len(assistant_message) <= 10000:
        await message.channel.send(assistant_message[0:1999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[1999:3999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[3999:5999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[5999:7999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[7999:])
    elif 10000 < len(assistant_message) <= 12000:
        await message.channel.send(assistant_message[0:1999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[1999:3999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[3999:5999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[5999:7999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[7999:9999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[9999:])
    elif 12000 < len(assistant_message) <= 14000:
        await message.channel.send(assistant_message[0:1999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[1999:3999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[3999:5999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[5999:7999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[7999:9999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[9999:11999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[11999:])
    elif 14000 < len(assistant_message) <= 16000:
        await message.channel.send(assistant_message[0:1999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[1999:3999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[3999:5999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[5999:7999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[7999:9999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[9999:11999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[11999:13999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[13999:])
    elif 16000 < len(assistant_message) <= 18000:
        await message.channel.send(assistant_message[0:1999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[1999:3999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[3999:5999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[5999:7999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[7999:9999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[9999:11999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[11999:13999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[13999:15999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[15999:])
    else:
        await message.channel.send(assistant_message[0:1999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[1999:3999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[3999:5999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[5999:7999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[7999:9999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[9999:11999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[11999:13999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[13999:15999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[15999:17999])
        await asyncio.sleep(0.1)
        await message.channel.send(assistant_message[17999:])
    sleep(45)

# Run the bot
bot.run(TOKEN)
