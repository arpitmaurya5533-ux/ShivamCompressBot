# Telegram Video Compressor Bot

This bot compresses videos up to 2GB to 480p for storage.

## Setup (Local)

1. Install Python 3.8+
2. Install ffmpeg: Download from https://ffmpeg.org/download.html and add to PATH
3. Clone or download this repo
4. Install dependencies: `pip install -r requirements.txt`
5. Create a `.env` file with your credentials:

```
API_ID=your_api_id
API_HASH=your_api_hash
BOT_TOKEN=your_bot_token
MONGO_URI=your_mongodb_uri
LOG_CHANNEL=your_log_channel_id
OWNER_ID=your_owner_user_id
```

6. Add `start.jpg` image in the root directory
7. Run: `python main.py`

## Deployment

### Heroku

1. Create a Heroku app
2. Add buildpack: `https://github.com/jonathanong/heroku-buildpack-ffmpeg-latest.git`
3. Set environment variables in Heroku dashboard
4. Upload `start.jpg` via Heroku CLI or dashboard
5. Deploy the code

### Render

1. Create a new Web Service
2. Connect your GitHub repo
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `python main.py`
5. Add environment variables
6. Upload `start.jpg` to the service (or use a URL)
7. Deploy

Note: Render has a 750hr/month free tier, but for bots, use persistent services.

### Koyeb

1. Create a new service
2. Select Python
3. Set build command: `pip install -r requirements.txt`
4. Set run command: `python main.py`
5. Add environment variables
6. Upload files including `start.jpg`
7. Deploy

Note: Ensure the platform supports ffmpeg; you may need to install it in the build process.

## Usage

- Start the bot with /start
- Send a video (up to 2GB)
- Receive compressed 480p video

## Features

- Compresses to 480p
- Logs to channel
- Stores logs in MongoDB
- Inline buttons for developer and updates (update URLs in code)