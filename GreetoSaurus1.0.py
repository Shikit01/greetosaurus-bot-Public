import discord
from discord.ext import commands

DISCORD_TOKEN = "MTQ2OTY2Nzg4NjQyNjQ4OTAxMw.GF7tsD.uHjlqZkaJS_0bDY7hvOxCzjNb80rkFBCX5zhpc"


intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!",intents=intents)

@bot.event
async def on_ready():
    print(f"GreetoSaurus ist online als {bot.user}")

@bot.event
async def on_member_join(member):
    welcome_channel = discord.utils.get(member.guild.text_channels, name="welcome")
    if welcome_channel is None:
        return

    try:

        await welcome_channel.send(
            f"👋 Welcome {member.mention} to the 2B Server!",
            file=discord.File("T-Bilal1.png")
        )
        print("Welcome Nachricht gesendet")


    except Exception as e:
        print("Fehler beim Welcome System", e)

bot.run(DISCORD_TOKEN)