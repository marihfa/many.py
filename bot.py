
import discord
import random


def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>"
    password = ""
    for i in range(pass_length):
        password += random.choice(elements)
    return password


def flip_coin():
    return random.choice(["cara", "coroa"])


def gen_emodji():
    return random.choice(["🙂", "😂", "😎", "🤖", "🎉"])


intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f'Fizemos login como {client.user}')


@client.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content.startswith('$hello'):
        await message.channel.send("Hello!")
    elif message.content.startswith('$bye'):
        await message.channel.send("🙂")
    elif message.content.startswith('$GerarSenha'):
        await message.channel.send(gen_pass(8))
    elif message.content.startswith('$coin'):
        await message.channel.send(flip_coin())
    elif message.content.startswith('$smile'):
        await message.channel.send(gen_emodji())
    else:
        await message.channel.send(message.content)


client.run("meu token")
