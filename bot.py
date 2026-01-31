import os
import logging
from io import BytesIO
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from PIL import Image

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Get bot token from environment variable
BOT_TOKEN = os.getenv('BOT_TOKEN')

if not BOT_TOKEN:
    logger.error("BOT_TOKEN environment variable not set!")
    exit(1)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    await update.message.reply_text(
        f'Привет, {user.first_name}! 👋\n\n'
        'Я могу конвертировать ваши фото в PDF документы.\n'
        'Просто отправь мне фото, и я преобразую его в PDF!\n\n'
        'Ты также можешь отправить несколько фото в одном сообщении для создания многостраничного PDF.'
    )

async def convert_single_photo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Convert single photo to PDF (taking only the largest version)."""
    try:
        # Get all photos from the message
        photos = update.message.photo
        
        if not photos:
            await update.message.reply_text("Please send a photo to convert to PDF.")
            return
        
        # Get the largest photo (last in the array) - this is what we want
        photo = photos[-1]
        
        # Уведомляем пользователя о начале обработки
        processing_message = await update.message.reply_text("Конвертирую ваше фото в PDF...")
        
        # Get file object
        file = await photo.get_file()
        
        # Download photo to memory
        photo_bytes = await file.download_as_bytearray()
        
        # Open image with Pillow
        image = Image.open(BytesIO(photo_bytes))
        
        # Convert to RGB if necessary (PDF requires RGB mode)
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Save as PDF in memory
        pdf_buffer = BytesIO()
        image.save(pdf_buffer, format='PDF')
        pdf_buffer.seek(0)
        
        # Send PDF back to user
        await update.message.reply_document(
            document=pdf_buffer,
            filename='converted.pdf',
            caption="Вот ваше фото, преобразованное в PDF! 📄"
        )
        
        # Delete processing message
        await processing_message.delete()
        
        logger.info(f"Successfully converted photo to PDF for user {update.effective_user.id}")
        
    except Exception as e:
        logger.error(f"Error converting photo to PDF: {e}")
        await update.message.reply_text(
            "Извините, не удалось преобразовать ваше фото в PDF. Пожалуйста, попробуйте еще раз."
        )

async def handle_multiple_photos(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle multiple photos in one message."""
    try:
        # Get all photos from the message
        photos = update.message.photo
        
        # For single photo messages, Telegram still sends multiple sizes
        # We want only the largest version, not all sizes
        if len(photos) >= 1:
            # Handle as single photo - take the largest size (last in array)
            await convert_single_photo(update, context)
            return
        
        # Уведомляем пользователя о начале обработки
        processing_message = await update.message.reply_text("Конвертирую ваши фото в PDF...")
        
        # Process multiple distinct photos (when user sends multiple different photos)
        images = []
        for photo in photos:
            # Get each photo
            file = await photo.get_file()
            photo_bytes = await file.download_as_bytearray()
            image = Image.open(BytesIO(photo_bytes))
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            images.append(image)
        
        # Create multi-page PDF
        pdf_buffer = BytesIO()
        # Save first image and append others
        images[0].save(
            pdf_buffer, 
            format='PDF', 
            save_all=True, 
            append_images=images[1:]
        )
        pdf_buffer.seek(0)
        
        # Send PDF back to user
        await update.message.reply_document(
            document=pdf_buffer,
            filename='converted_multipage.pdf',
            caption=f"Вот ваши {len(images)} фото, преобразованные в многостраничный PDF! 📄"
        )
        
        # Delete processing message
        await processing_message.delete()
        
        logger.info(f"Successfully converted {len(images)} photos to PDF for user {update.effective_user.id}")
        
    except Exception as e:
        logger.error(f"Error converting multiple photos to PDF: {e}")
        await update.message.reply_text(
            "Извините, не удалось преобразовать ваши фото в PDF. Пожалуйста, попробуйте еще раз."
        )

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Log errors caused by Updates."""
    logger.error(f"Exception while handling an update: {context.error}")

def main() -> None:
    """Start the bot."""
    # Create the Application and pass it your bot's token
    application = Application.builder().token(BOT_TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.PHOTO, handle_multiple_photos))
    
    # Add error handler
    application.add_error_handler(error_handler)

    # Run the bot until the user presses Ctrl-C
    logger.info("Bot is starting...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()