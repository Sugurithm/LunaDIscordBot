import discord
import os
from dotenv import load_dotenv

from message_command.message_command_factory import MessageCommandFactory

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.playing, name="made by @suguru.O"))


@client.event
async def on_message(message):
    if message.author == client.user:
        return
    
    print(message.content)

    message_command = MessageCommandFactory.create(message, client)
    if message_command is not None:
        await message_command.execute()
        return


def main() -> None:
    token = os.getenv("DISCORD_BOT_TOKEN")
    if not token:
        raise RuntimeError("DISCORD_BOT_TOKEN is not set. Please set it in .env file.")
    client.run(token)


if __name__ == "__main__":
    main()
