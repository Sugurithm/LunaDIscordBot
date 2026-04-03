from message_command.hello_message import HelloMessageCommand
from message_command.map_pick import MapPickCommand
from message_command.help_command import HelpCommand
from message_command.gmarn_image import GmarnImageCommand

class MessageCommandFactory:
    
    @staticmethod
    def create(message, client):
        if message.content.startswith("!hello"):
            return HelloMessageCommand(message, client)
        elif message.content.startswith("!map") or message.content.startswith("!onmap") or message.content.startswith("!offmap"):
            return MapPickCommand(message, client)
        elif message.content.startswith("!help"):
            return HelpCommand(message, client)
        elif message.content.startswith("!gmarn"):
            return GmarnImageCommand(message, client)
        else:
            return None