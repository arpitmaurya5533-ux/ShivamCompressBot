import os
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import ffmpeg
from pymongo import MongoClient
import config

app = Client("video_compressor", api_id=config.API_ID, api_hash=config.API_HASH, bot_token=config.BOT_TOKEN)

mongo = MongoClient(config.MONGO_URI)
db = mongo['video_bot']

@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_photo(
        photo="start.jpg",  # Add your start image here
        caption="Welcome to Video Compressor Bot!\n\nCompress your videos up to 2GB to 480p for storage.",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("DEVELOPER", url="https://t.me/yourdeveloper")],  # Replace with actual
            [InlineKeyboardButton("UPDATE", url="https://t.me/yourupdates")]  # Replace with actual
        ])
    )

@app.on_message(filters.video)
async def compress_video(client, message):
    user = message.from_user
    video = message.video

    if video.file_size > 2 * 1024 * 1024 * 1024:  # 2GB
        await message.reply("Video file size exceeds 2GB limit.")
        return

    # Send processing message
    processing_msg = await message.reply("Processing your video... Please wait.")

    try:
        # Download video
        file_path = await message.download()

        # Compress to 480p
        output_path = file_path.rsplit('.', 1)[0] + "_compressed.mp4"
        ffmpeg.input(file_path).output(output_path, vf="scale=-2:480", preset="fast").run()

        # Send compressed video
        await message.reply_video(
            video=output_path,
            caption=f"Compressed to 480p\nOriginal size: {video.file_size / (1024*1024):.2f} MB"
        )

        # Log to channel
        await client.send_message(
            config.LOG_CHANNEL,
            f"Video compressed for user {user.id} ({user.username or user.first_name})\nFile: {video.file_name}"
        )

        # Store in DB
        db.logs.insert_one({
            "user_id": user.id,
            "username": user.username,
            "file_name": video.file_name,
            "original_size": video.file_size,
            "timestamp": message.date
        })

        # Clean up
        os.remove(file_path)
        os.remove(output_path)

        # Delete processing message
        await processing_msg.delete()

    except Exception as e:
        await processing_msg.edit(f"Error processing video: {str(e)}")
        # Log error
        await client.send_message(config.LOG_CHANNEL, f"Error for user {user.id}: {str(e)}")

if __name__ == "__main__":
    app.run()