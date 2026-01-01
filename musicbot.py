from pyrogram import Client, filters
from pytgcalls import PyTgCalls
from pytgcalls.types.input_stream import AudioPiped
import yt_dlp
import os

API_ID = 36768373
API_HASH = "0ee1953ccd5c57b2da47b8b693d3f06c"
BOT_TOKEN = "8559142436:AAHDlAIO7KTVlHI08yJZKM2mDeQa2z8l7gI"

app = Client(
    "musicbot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

vc = PyTgCalls(app)

def download_audio(url):
    ydl_opts = {
        "format": "bestaudio",
        "outtmpl": "song.mp3",
        "quiet": True
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return "song.mp3"

@app.on_message(filters.command("play") & filters.group)
async def play(_, message):
    if len(message.command) < 2:
        await message.reply("Usage: /play youtube_link")
        return

    url = message.command[1]
    file = download_audio(url)

    await vc.join_group_call(
        message.chat.id,
        AudioPiped(file)
    )

    await message.reply("Playing music in voice chat.")

@app.on_message(filters.command("stop") & filters.group)
async def stop(_, message):
    await vc.leave_group_call(message.chat.id)
    await message.reply("Music stopped.")

app.start()
vc.start()
print("VC Music Bot Running")
idle()
