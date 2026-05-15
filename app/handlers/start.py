"""Start handler for NEXUS BOT"""

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from app.database.db import get_or_create_user, get_db
from app.keyboards.inline_buttons import main_menu_keyboard, help_keyboard
from app.utils.logger import logger

router = Router()

@router.message(CommandStart())
async def start_handler(message: Message):
    """Handle /start command"""
    try:
        # Get database
        db = next(get_db())
        
        # Create or get user
        user = get_or_create_user(
            db=db,
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name
        )
        
        logger.info(f"User started: {user.telegram_id} (@{user.username})")
        
        welcome_text = f"""
🤖 <b>NEXUS BOT - Welcome to the Future!</b> 🤖

Salom {message.from_user.first_name}! 👋

Men dunyoda birinchi bo'lgan <b>NEXUS AI BOT</b> - noyob xususiyatlar bilan to'lgan!

<b>🎯 Nima qila olaman:</b>
• 🧠 AI suhbat (Google Gemini)
• 🎨 Rasm yaratish
• 🔍 Web qidirish
• 🌐 30+ til tarjimasi
• 💰 Kripto kurslar
• 🎮 Mini o'yinlar
• 📊 Statistika
• ⚙️ Sozlamalar

Boshlash uchun tugmani bosing! 👇
"""
        
        await message.answer(welcome_text, reply_markup=main_menu_keyboard())
        
    except Exception as e:
        logger.error(f"Start handler error: {str(e)}")
        await message.answer("❌ Xatolik yuz berdi. Iltimos qayta harakat qilib ko'ring.")


@router.message(Command("help"))
async def help_handler(message: Message):
    """Handle /help command"""
    help_text = """
📚 <b>NEXUS BOT Yordami</b> 📚

<b>📋 Asosiy Buyruqlar:</b>
/start - Botni boshlash
/menu - Asosiy menyu
/help - Bu yordamni ko'rish
/clear - Chat tarixini o'chirish
/stats - Statistika ko'rish
/settings - Sozlamalar

<b>🎯 Xususiyatlar:</b>

<b>1. 💬 AI Chat</b>
Google Gemini bilan haqiqiy suhbat. Savollar bering, javoblar oling!

<b>2. 🎨 Rasm Yaratish</b>
AI yordamida o'zingiz xohlagan rasmni yarating!

<b>3. 🔍 Web Qidirish</b>
Internet'dan haqiqiy vaqtda ma'lumot qidiring.

<b>4. 🌐 Tarjima</b>
30+ tilga tezda tarjima qiling.

<b>5. 💰 Kripto Kurslar</b>
Joriy Bitcoin, Ethereum va boshqa kriptokurrency kurslarini bilib oling.

<b>6. 🎮 O'yinlar</b>
Qiziqarli mini o'yinlarni o'ynang!

<b>7. 📊 Statistika</b>
O'zingizning foydalanish statistikasini ko'ring.

<b>8. ⚙️ Sozlamalar</b>
Tilni va boshqa parametrlarni o'rnating.

<b>❓ Savollaringiz bormi?</b>
/feedback buyruqi bilan bizga xabar yuboring!
"""
    
    await message.answer(help_text, reply_markup=help_keyboard())


@router.message(Command("menu"))
async def menu_handler(message: Message):
    """Handle /menu command"""
    menu_text = """
📋 <b>NEXUS BOT Menyu</b> 📋

Quyidagi xususiyatlardan birini tanlang:
"""
    
    await message.answer(menu_text, reply_markup=main_menu_keyboard())


@router.message(Command("clear"))
async def clear_handler(message: Message):
    """Handle /clear command"""
    try:
        from app.services.gemini_service import gemini_service
        
        await gemini_service.clear_memory(message.from_user.id)
        logger.info(f"Cleared chat history for user {message.from_user.id}")
        
        await message.answer("✅ Chat tarixingiz o'chirildi. Yangi suhbatni boshlashimiz mumkin!")
        
    except Exception as e:
        logger.error(f"Clear handler error: {str(e)}")
        await message.answer("❌ Xatolik yuz berdi.")


@router.message(Command("stats"))
async def stats_handler(message: Message):
    """Handle /stats command"""
    try:
        db = next(get_db())
        from app.database.models import UserStats
        
        stats = db.query(UserStats).filter(UserStats.telegram_id == message.from_user.id).first()
        
        if stats:
            stats_text = f"""
📊 <b>Sizning Statistika</b> 📊

💬 Xabar yuborildi: {stats.messages_sent}
🤖 AI chat: {stats.ai_chats}
🎨 Rasm yaratildi: {stats.images_generated}
🔍 Qidirish: {stats.searches_made}
🌐 Tarjimalar: {stats.translations_done}
🎮 O'yinlar: {stats.games_played}
⏱️ Jami vaqt: {stats.total_usage_time // 60} daqiqa

Botdan aktivna foydalanayotganingizga raxmat! 🙏
"""
            await message.answer(stats_text)
        else:
            await message.answer("❌ Statistika topilmadi.")
        
        db.close()
        
    except Exception as e:
        logger.error(f"Stats handler error: {str(e)}")
        await message.answer("❌ Xatolik yuz berdi.")


@router.message(Command("settings"))
async def settings_handler(message: Message):
    """Handle /settings command"""
    settings_text = """
⚙️ <b>Sozlamalar</b> ⚙️

🔧 Quyidagi sozlamalarni o'rnatishingiz mumkin:

1. 🌐 Til: Uzbek, Русский, English
2. 🎨 Tema: Yorug', Qorong'i
3. 🔔 Bildirishnomalar: Yoqilgan/O'chirilgan
4. 🤖 AI Xususiyat: Do'stona, Professional, Ijodiy
5. 📱 Auto tarjima: Yoqilgan/O'chirilgan

Sozlamalarni o'rnatish uchun menyu tugmasini bosing!
"""
    
    await message.answer(settings_text, reply_markup=help_keyboard())
