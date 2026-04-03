import discord
from message_command.message_command_interface import IMessageCommand

class HelpCommand(IMessageCommand):
    def __init__(self, message, client):
        super().__init__(message, client)

    async def execute(self):
        embed = discord.Embed(
            title="Bot の使い方 (コマンド一覧)",
            description="利用可能なコマンドとその説明",
            color=discord.Color.yellow()
        )
        
        embed.add_field(name="!hello", value="あいさつ", inline=False)
        embed.add_field(name="!map", value="すべてのマップからランダムに1つピック", inline=False)
        embed.add_field(name="!onmap", value="現在のローテーションに含まれるマップからランダムに1つピック", inline=False)
        embed.add_field(name="!offmap", value="現在のローテーションから外れているマップからランダムに1つピック", inline=False)
        embed.add_field(name="!help", value="このメッセージを表示", inline=False)

        await self.message.channel.send(embed=embed)
