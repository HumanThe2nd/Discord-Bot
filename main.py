# main.py
# Author: Dan Shan
# Created: 2026-01-02
# Description: Curently a template to test the setup of a Discord bot using discord.py.
import os
from dotenv import load_dotenv
import discord
from discord.ext import commands

# Load environment variables from .env file (only needed for local testing)
load_dotenv()

# Get token from environment (works locally AND on Wispbyte)
TOKEN = os.getenv('BOT_TOKEN')

if not TOKEN:
    raise ValueError("BOT_TOKEN not found! Make sure it's in .env (local) or set in hosting environment variables.")

# Set up intents
intents = discord.Intents.default()
intents.message_content = True  # Required to read message content

# Create bot instance
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('Bot is ready!')

@bot.command()
async def ping(ctx):
    await ctx.send('Pong! 🏓')

# Run the bot
bot.run(TOKEN)