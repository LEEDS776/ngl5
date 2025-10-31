import requests
import random
import time
from datetime import datetime
import uuid
import asyncio

counter = 0

async def send_message(username, message):
    global counter
    while True:
        try:
            now = datetime.now()
            formatted_date = now.strftime("%H:%M")
            device_id = uuid.uuid4().hex

            url = "https://ngl.link/api/submit"
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/109.0",
                "Accept": "*/*",
                "Accept-Language": "en-US,en;q=0.5",
                "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
                "X-Requested-With": "XMLHttpRequest",
                "Sec-Fetch-Dest": "empty",
                "Sec-Fetch-Mode": "cors",
                "Sec-Fetch-Site": "same-origin",
                "Referer": f"https://ngl.link/{username}",
                "Origin": "https://ngl.link"
            }
            body = f"username={username}&question={message}&deviceId={device_id}&gameSlug=&referrer="

            response = requests.post(url, headers=headers, data=body)

            if response.status_code != 200:
                print(f"[{formatted_date}] [Err] Ratelimited")
                await asyncio.sleep(25)
            else:
                counter += 1
                print(f"[{formatted_date}] [Msg] Sent: {counter}")
        except Exception as e:
            print(f"[{formatted_date}] [Err] {e}")
            await asyncio.sleep(5)

async def main():
    username = input("Masukkan username NGL target: ")
    message = input("Masukkan pesan spam: ")

    tasks = [send_message(username, message) for _ in range(10)] #Ganti 10 dengan jumlah thread yang lo mau

    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())
