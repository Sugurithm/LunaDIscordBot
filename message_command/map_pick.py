import os
import random
import discord
from message_command.message_command_interface import IMessageCommand

class MapPickCommand(IMessageCommand):
    def __init__(self, message, client):
        super().__init__(message, client)
        self.map_pool_on_rotation = [
            "Bind",
            "Breeze",
            "Fracture",
            "Haven",
            "Lotus",
            "Pearl",
            "Split"
        ]

        self.map_pool_off_rotation = [
            "Abyss",
            "Corrode",
            "Sunset",
            "Ascent",
            "Icebox"
        ]

    async def execute(self):
        command = self.message.content.split()[0]
        if command == "!onmap":
            pool = self.map_pool_on_rotation
        elif command == "!offmap":
            pool = self.map_pool_off_rotation
        else:
            pool = self.map_pool_on_rotation + self.map_pool_off_rotation

        selected_map = random.choice(pool)
        
        embed = discord.Embed(
            title=f"The selected map is **{selected_map}**!",
            color=discord.Color.yellow()
        )
        
        image_path = f"assets/valorant_map/{selected_map.lower()}.png"
        
        if os.path.exists(image_path):
            file = discord.File(image_path, filename="map_thumbnail.png")
            embed.set_image(url="attachment://map_thumbnail.png")
            await self.message.channel.send(file=file, embed=embed)
        else:
            await self.message.channel.send(embed=embed)
