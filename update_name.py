from telethon import TelegramClient
import asyncio
import datetime
from telethon.tl.functions.account import UpdateProfileRequest


# 🔑 Bu joyga o'zingizning ma'lumotlaringizni yozing
api_id = 20875000
api_hash = "4c1e427406d3461d52da3acc3c923a0c"

client = TelegramClient("session_name", api_id, api_hash)


async def update_name():
    while True:
      now = datetime.datetime.now().strftime("%H:%M")  
      time_small = now.translate(str.maketrans("0123456789:", "₀₁₂₃₄₅₆₇₈₉:"))
      first_name = f"Abdusamadov {time_small}"
      await client(UpdateProfileRequest(first_name=first_name))
      print(f"Updated name to: {first_name}")
      await asyncio.sleep(60)


async def main():
    await client.start()
    print("Logged in successfully!")
    await update_name()


with client:
    client.loop.run_until_complete(main())