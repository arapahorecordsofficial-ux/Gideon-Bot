import os
from twitchio.ext import commands

bot = commands.Bot(token=os.getenv("TWITCHIO_TOKEN"))
