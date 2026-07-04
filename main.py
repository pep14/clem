import discord
import random
import get


SHYNESS = 30

with open("clemQuotes.txt", "r") as file:
    RESPONSES = file.read().split("\n")


class Client(discord.Client):
    async def on_ready(self) -> None:
        print(f"{self.user}")

    async def on_message(self, message: discord.Message) -> None:
        content = message.content
        raw = content.lower()
        author = message.author
        channel = message.channel

        print(f"\n{author.display_name} (@{author.name}) <@{author.id}>\n#{channel.name} <#{channel.id}>\n\"{content}\"")

        if author.id == self.application_id:
            return

        responding = True \
            if "clem" in raw or "grakata" in raw \
            else SHYNESS == random.randint(0, SHYNESS)

        if responding:
            await channel.send(random.choice(RESPONSES))


intents = discord.Intents.default()
intents.message_content = True

client = Client(intents=intents)
client.run(get.token())
