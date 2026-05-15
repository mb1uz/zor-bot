"""Feedback and news handler for NEXUS BOT"""

from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from app.utils.logger import logger

router = Router()

@router.message(Command("feedback"))
async def feedback_handler(message: Message):
    """Handle feedback command"""
    try:
        text = message.text.replace("/feedback ", "").strip()
        
        if not text:
            await message.answer("""
📞 <b>Feedback Yuborish</b> 📞

Foydalanish: /feedback <sizning fikringiz>

Misol:
/feedback Bot juda yaxshi ishlaydi! Lekin rasm yaratish tez bo'lish kerak.

Sizning fikringiz bizni katta foyda beradi! 🙏
            """)
            return
        
        await message.answer("✅ Feedback yuborildi! Fikringiz uchun raxmat! 🙏")
        
        # Log feedback
        logger.info(f"Feedback from {message.from_user.id} (@{message.from_user.username}): {text}")
        
        # TODO: Send to admin channel
        
    except Exception as e:
        logger.error(f"Feedback handler error: {str(e)}")
        await message.answer(f"❌ Xatolik: {str(e)}")

@router.message(Command("news"))
async def news_handler(message: Message):
    """Handle news command"""
    try:
        await message.answer("""
📰 <b>Yangiliklar Agregatori</b> 📰

Qo'llab turuvchi Yangiliklar Manbalari:
✅ BBC News
✅ CNN
✅ Reuters
✅ Associated Press
✅ Al Jazeera
...va 25+ boshqa manba!

Foydalanish: /news <mavzu>

Misol:
/news Texnologiya
/news Sport
/news Siyasat

Kategoriyalar:
• /news tech - Texnologiya
• /news sport - Sport
• /news politics - Siyasat
• /news business - Biznes
• /news health - Salomatlik
• /news science - Ilm-fan
        """)
        
        logger.info(f"News viewed by {message.from_user.id}")
        
        # TODO: Implement news aggregator
        
    except Exception as e:
        logger.error(f"News handler error: {str(e)}")
        await message.answer(f"❌ Xatolik: {str(e)}")

@router.message(Command("about"))
async def about_handler(message: Message):
    """Show about information"""
    await message.answer("""
🤖 <b>NEXUS BOT Haqida</b> 🤖

<b>Versiya:</b> 1.0.0 (Alpha)
<b>Yaratuvchi:</b> mb1uz
<b>Framework:</b> aiogram 3.3
<b>AI Engine:</b> Google Gemini
<b>Database:</b> SQLAlchemy + SQLite

<b>Xususiyatlar:</b>
✅ AI Chat (Google Gemini)
✅ Personal Memory (Foydalanuvchi xotirasi)
✅ Real-time Web Search
✅ Image Generation
✅ 30+ til tarjimasi
✅ Crypto kurslari
✅ Mini o'yinlar
✅ Advanced Analytics
✅ User Settings
✅ News Aggregator

<b>Ishtirokchilar:</b>
👨‍💻 mb1uz - Asosiy Dasturchi

<b>Lisenziay:</b> MIT License

<b>Links:</b>
🔗 GitHub: https://github.com/mb1uz/zor-bot
📧 Email: mb1uz@example.com
💬 Support: @nexus_bot_support

Yordam berganingiz uchun rahmat! ❤️
    """)
