from discord.ext import commands
import discord

TOKEN = 'TOKEN'

intents = discord.Intents.default()
intents.message_content = True  # WAJIB agar command bisa dibaca

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot {bot.user} telah online')

@bot.command()
async def hello(ctx):
    await ctx.send(
        'Hello, {}! Jangan lupa subscribenya ya :)'.format(
            ctx.author.name.title()
        )
    )

bot.run(TOKEN)

