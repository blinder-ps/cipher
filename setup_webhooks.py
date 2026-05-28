import asyncio
import os

import discord
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_BOT_TOKEN")
if not TOKEN:
    raise SystemExit("Set DISCORD_BOT_TOKEN in .env before running this script.")

intents = discord.Intents.default()
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    print("\nProcessing channels...\n")

    results = {}

    for guild in client.guilds:
        print(f"\nServer: {guild.name}\n")

        for channel in guild.text_channels:
            try:
                hooks = await channel.webhooks()

                if hooks:
                    webhook = hooks[0]
                    print(f"Existing -> {channel.name}")
                else:
                    webhook = await channel.create_webhook(name="Signal Bot")
                    print(f"Created -> {channel.name}")

                results[channel.name] = webhook.url

            except Exception as e:
                print(f"Failed {channel.name}: {e}")

    print("\n========= ALL WEBHOOKS =========\n")

    for name, url in results.items():
        print(f"{name} = {url}")

    print("\n========= ENV FORMAT =========\n")

    for name, url in results.items():
        key = f"DISCORD_WEBHOOK_{name.upper().replace('-', '_')}"
        print(f"{key}={url}")

    await client.close()


asyncio.run(client.start(TOKEN))
