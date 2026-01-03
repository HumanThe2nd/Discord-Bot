# Discord Bot: main.py
# Author: Dan Shan
# Created: 2026-01-02
# Last updated: 2026-01-03
# Description: An experimental Discord bot using discord.py 
# View the HELP_MESSAGE string for a list of commands
# All commands are sorted lexicographically

from dotenv import load_dotenv
import os
import discord
import requests
from discord.ext import commands

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="=", intents=intents, help_command=None, case_insensitive=True)

# Help message with commands in alphabetical order
HELP_MESSAGE = (
    "**Bot Commands**\n\n"
    "`=cat` sends a cat image or gif\n"
    "`=fact` sends a useless fact\n"
    "`=hello` replies with *Hello there! 👋* (also: `=hi`, `=hey`, `=sup`, `=yo`)\n"
    "`=help` shows this message (also: `=commands`, `=info`)\n"
    "`=joke` sends a dad joke\n"
    "`=meme` sends a meme\n"
    "`=no` sends a random rejection reason/excuse (also: `=reject`, '=rejection')\n"
    "`=prune <number>` deletes messages (default: 5, max: 100)\n"
    "`=quote` sends an inspirational quote\n"
    "Aliases: `=clear`, `=purge` | Requires **Manage Messages** permission\n\n"
    "*Replies avoid pings unless needed.*"
)
@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('Bot is ready!')

# === Commands in alphabetical order ===

# Random Cat Picture
@bot.command()
async def cat(ctx):
    try:
        resp = requests.get('https://api.thecatapi.com/v1/images/search')
        if resp.status_code == 200:
            url = resp.json()[0]['url']
            embed = discord.Embed()
            embed.set_image(url=url)
            await ctx.reply(embed=embed, mention_author=False)
        else:
            await ctx.reply("Internal error, no cats found.", mention_author=False)
    except:
        await ctx.reply("Internal error, cat machine not responding.", mention_author=False)

# Random Useless Fact
@bot.command()
async def fact(ctx):
    try:
        resp = requests.get('https://uselessfacts.jsph.pl/random.json?language=en')
        if resp.status_code == 200:
            fact_text = resp.json()['text']
            await ctx.reply(f"**Did you know?**\n{fact_text}", mention_author=False)
        else:
            await ctx.reply("Internal error, no facts available.", mention_author=False)
    except:
        await ctx.reply("Internal error, fact API is down.", mention_author=False)

# Greeting commands
@bot.command(aliases=["hi", "hey", "sup", "yo"])
async def hello(ctx):
    await ctx.reply("Hello 👋", mention_author=False)

# Help command
@bot.command(aliases=["commands", "info"])
async def help(ctx):
    await ctx.reply(HELP_MESSAGE, mention_author=False)

# Dad Joke
@bot.command()
async def joke(ctx):
    try:
        resp = requests.get('https://icanhazdadjoke.com/', headers={'Accept': 'application/json'})
        if resp.status_code == 200:
            joke = resp.json()['joke']
            await ctx.reply(joke, mention_author=False)
        else:
            await ctx.reply("Internal error, couldn't fetch a joke.", mention_author=False)
    except:
        await ctx.reply("Internal error, joke API is down.", mention_author=False)

# Random Meme
@bot.command()
async def meme(ctx):
    try:
        resp = requests.get('https://meme-api.com/gimme')
        if resp.status_code == 200:
            data = resp.json()
            embed = discord.Embed(title=data['title'], url=data['postLink'])
            embed.set_image(url=data['url'])
            embed.set_footer(text=f"👍 {data['ups']} | Subreddit: r/{data['subreddit']}")
            await ctx.reply(embed=embed, mention_author=False)
        else:
            await ctx.reply("Internal error, meme generator is down.", mention_author=False)
    except:
        await ctx.reply("Internal error, failed to load meme.", mention_author=False)

# Random Rejection Reason
@bot.command(aliases=["reject", "rejection"])
async def no(ctx):
    try:
        resp = requests.get('https://naas.isalman.dev/no')
        if resp.status_code == 200:
            data = resp.json()
            reason = data['reason']
            await ctx.reply(f"**Sorry, but...**\n{reason}", mention_author=False)
        else:
            await ctx.reply("Internal error, couldn't retrieve rejection.", mention_author=False)
    except:
        await ctx.reply("Internal error, rejection service is unavailable.", mention_author=False)

# Prune / Clear messages
@bot.command(aliases=["clear", "purge"])
@commands.has_permissions(manage_messages=True)
async def prune(ctx, amount: int = 5):
    if amount <= 0:
        await ctx.reply("Please use a positive number.", mention_author=False)
        return
    if amount > 100:
        await ctx.reply("100 max deletions per command.", mention_author=False)
        return
  
    deleted = await ctx.channel.purge(limit=amount + 1)
    confirm = await ctx.reply(f"Deleted {len(deleted) - 1} message(s).", mention_author=False)
    await confirm.delete(delay=5)

@prune.error
async def prune_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.reply("You don't have permission to delete messages.", mention_author=False)

# Random Quote
@bot.command()
async def quote(ctx):
    try:
        resp = requests.get('https://dummyjson.com/quotes/random')
        if resp.status_code == 200:
            data = resp.json()
            await ctx.reply(f"\"{data['quote']}\"\n— **{data['author']}**", mention_author=False)
        else:
            await ctx.reply("Internal error, no quotes found.", mention_author=False)
    except:
        await ctx.reply("Internal error, quote service down.", mention_author=False)

# Run the bot
bot.run(TOKEN)