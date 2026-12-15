
import os
from twitchio.ext import commands

class Gideon(commands.Bot):
    def __init__(self):
        super().__init__(
            token=os.environ["TWITCHIO_TOKEN"],
            prefix="!",
            initial_channels=[
                os.environ["TWITCH_CHANNEL"]
            ]
        )

    async def event_ready(self):
        print(f"Gideon connected as {self.nick}")

    async def event_message(self, message):
        if message.echo:
            return
        await self.handle_commands(message)

    @commands.command(name="hello")
    async def hello(self, ctx):
        await ctx.send(
            f"Hello, {ctx.author.name}! "
            "Gideon reporting for duty! 💚"
        )

if __name__ == "__main__":
    bot = Gideon()
    bot.run()
