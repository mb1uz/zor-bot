import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import BotCommand
from config import settings
from app.utils.logger import logger
from app.handlers import start, ai_chat
from app.database.models import SessionLocal, Base, engine

# Initialize bot and dispatcher
bot = Bot(token=settings.TELEGRAM_BOT_TOKEN, parse_mode="HTML")
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

# Include routers
dp.include_router(start.router)
dp.include_router(ai_chat.router)

async def setup_commands():
    """Set up bot commands"""
    commands = [
        BotCommand(command="start", description="🎉 Start the bot"),
        BotCommand(command="menu", description="📋 Show main menu"),
        BotCommand(command="help", description="📚 Show help information"),
        BotCommand(command="clear", description="🗑️ Clear chat history"),
        BotCommand(command="stats", description="📊 Show your statistics"),
        BotCommand(command="settings", description="⚙️ Open settings"),
        BotCommand(command="feedback", description="📞 Send feedback"),
    ]
    await bot.set_my_commands(commands)
    logger.info("Bot commands set up")

async def main():
    """Main function"""
    try:
        # Create database tables
        Base.metadata.create_all(bind=engine)
        logger.info("Database initialized")
        
        # Setup commands
        await setup_commands()
        
        # Start polling
        logger.info("🤖 NEXUS BOT started!")
        logger.info(f"Bot username: @{(await bot.get_me()).username}")
        
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
        
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}")
        raise
    finally:
        await bot.session.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Bot error: {str(e)}")
