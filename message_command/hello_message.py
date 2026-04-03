from message_command.message_command_interface import IMessageCommand

class HelloMessageCommand(IMessageCommand):
    def __init__(self, message, client):
        super().__init__(message, client)

    async def execute(self):
        await self.message.channel.send("Hello!")
