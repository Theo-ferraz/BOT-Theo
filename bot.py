import discord
from discord.ext import commands
import random
# A variável intents armazena as permissões do bot
intents = discord.Intents.default()
# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True
# Criar um bot e passar as permissões
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    
        await ctx.send(f'Olá! eu sou um bot {bot.user}!')
@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)


@bot.command()
async def heh(ctx, count_heh = 5):
        await ctx.send("he" * count_heh)
bot.run
from pil import image
image_path_list = ["stick man1.jpg","stick maman2.jpg","stick man3.jpg","stick man"]
image_list = [image.open(file)for file in image_path_list]
image_list[0].save(
     'animation.gif',
     save_all=true,
     append_images = image_list[1:]
     duration = 1000,
     loop = 0

)
