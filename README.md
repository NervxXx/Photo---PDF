# Telegram Photo to PDF Converter Bot

A Telegram bot that converts photos to PDF documents using Python, python-telegram-bot, and Pillow libraries.

## Features

- Convert single photos to PDF
- Create multi-page PDFs from multiple photos sent in one message
- Real-time processing with user feedback
- Proper error handling and logging
- Secure token management via environment variables

## Prerequisites

- Python 3.7 or higher
- A Telegram account
- A bot token from [@BotFather](https://t.me/BotFather)

## Setup Instructions

### 1. Create a Telegram Bot

1. Open Telegram and search for [@BotFather](https://t.me/BotFather)
2. Send `/newbot` command
3. Follow the instructions to:
   - Choose a name for your bot
   - Choose a username for your bot (must end with "bot")
4. Copy the API token provided by BotFather

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variable

Set your bot token as an environment variable:

**Windows (PowerShell):**
```powershell
$env:BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
```

**Windows (Command Prompt):**
```cmd
set BOT_TOKEN=YOUR_BOT_TOKEN_HERE
```

**Linux/Mac:**
```bash
export BOT_TOKEN="YOUR_BOT_TOKEN_HERE"
```

Alternatively, you can create a `.env` file:
```
BOT_TOKEN=YOUR_BOT_TOKEN_HERE
```

### 4. Run the Bot

```bash
python bot.py
```

You should see:
```
INFO:__main__:Bot is starting...
```

The bot is now running and listening for messages!

## Usage

1. Find your bot in Telegram using its username
2. Send `/start` to see the welcome message
3. Send a photo to convert it to PDF
4. Send multiple photos in one message to create a multi-page PDF

## How It Works

1. User sends a photo to the bot
2. Bot downloads the photo to memory
3. Image is processed using Pillow library
4. Photo is converted to PDF format
5. PDF is sent back to the user as a document

## Deployment

### For Local Development
The bot runs continuously when you execute `python bot.py`. Press `Ctrl+C` to stop it.

### For Production (24/7 Hosting)

#### Option 1: Railway.app (Recommended for beginners)
1. Create an account at [railway.app](https://railway.app)
2. Create a new project
3. Connect your GitHub repository or upload files
4. Add environment variable `BOT_TOKEN` with your token
5. Deploy!

#### Option 2: PythonAnywhere
1. Create an account at [pythonanywhere.com](https://pythonanywhere.com)
2. Upload your files
3. Set up environment variables
4. Configure always-on task

#### Option 3: Heroku
1. Install Heroku CLI
2. Create a new app
3. Set environment variables
4. Deploy using git

## File Structure

```
tg_bot/
├── bot.py              # Main bot logic
├── requirements.txt    # Dependencies
└── README.md          # This file
```

## Dependencies

- **python-telegram-bot**: Official Python library for Telegram Bot API
- **Pillow**: Python Imaging Library for image processing

## Troubleshooting

### Common Issues

1. **"BOT_TOKEN environment variable not set!"**
   - Make sure you've set the BOT_TOKEN environment variable
   - Check that the variable name is exactly `BOT_TOKEN`

2. **Bot doesn't respond to messages**
   - Ensure the bot is running (`python bot.py`)
   - Check that you're sending actual photos, not files
   - Look at the console for error messages

3. **"Sorry, I couldn't convert your photo"**
   - The image format might not be supported
   - Try sending a different photo
   - Check console logs for detailed error information

### Getting Help

If you encounter issues:
1. Check the console output for error messages
2. Verify your bot token is correct
3. Ensure all dependencies are installed
4. Make sure you're sending photos (not documents)

## Contributing

Feel free to fork this project and add new features!

Some ideas for improvements:
- Add support for document images (JPG, PNG files)
- Implement quality settings for PDF output
- Add text overlay options
- Create web interface for batch processing

## License

This project is open source and available under the MIT License.