import discord
from message_command.message_command_interface import IMessageCommand

class GmarnImageCommand(IMessageCommand):
    def __init__(self, message, client):
        super().__init__(message, client)

    async def execute(self):
        try:
            file = discord.File("assets/others/gmarn.png", filename="gmarn.png")
            await self.message.channel.send(file=file)
        except FileNotFoundError:
            await self.message.channel.send("couldn't find gmarn.png")
