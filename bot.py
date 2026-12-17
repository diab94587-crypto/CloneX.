
import discord
from discord.ext import commands

TOKEN = "PUT_YOUR_BOT_TOKEN_HERE"

intents = discord.Intents.default()
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

subscribers = set()

@bot.event
async def on_ready():
    print(f"CloneX is online: {bot.user}")

@bot.command()
async def subscribe(ctx):
    subscribers.add(ctx.author.id)
    await ctx.reply("تم اشتراكك في إعلانات CloneX!")

@bot.command()
async def unsubscribe(ctx):
    subscribers.discard(ctx.author.id)
    await ctx.reply("تم إلغاء اشتراكك.")

@bot.command()
@commands.has_permissions(administrator=True)
async def broadcast(ctx, *, message):
    sent = 0
    for user_id in list(subscribers):
        user = bot.get_user(user_id)
        if user is None:
            continue
        try:
            await user.send(message)
            sent += 1
        except discord.Forbidden:
            continue
    await ctx.reply(f"تم إرسال الإعلان إلى {sent} مشترك.")

bot.run(TOKEN)
