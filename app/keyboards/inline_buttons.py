"""Inline buttons and keyboards for NEXUS BOT"""

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

def main_menu_keyboard() -> InlineKeyboardMarkup:
    """Main menu keyboard"""
    kb = InlineKeyboardBuilder()
    
    # First row
    kb.add(InlineKeyboardButton(text="💬 AI Chat", callback_data="ai_chat"))
    kb.add(InlineKeyboardButton(text="🎨 Rasm Yaratish", callback_data="image_gen"))
    
    # Second row
    kb.add(InlineKeyboardButton(text="🔍 Web Qidirish", callback_data="search"))
    kb.add(InlineKeyboardButton(text="🌐 Tarjima", callback_data="translate"))
    
    # Third row
    kb.add(InlineKeyboardButton(text="💰 Kripto", callback_data="crypto"))
    kb.add(InlineKeyboardButton(text="🎮 O'yinlar", callback_data="games"))
    
    # Fourth row
    kb.add(InlineKeyboardButton(text="📊 Statistika", callback_data="stats"))
    kb.add(InlineKeyboardButton(text="⚙️ Sozlamalar", callback_data="settings"))
    
    # Fifth row
    kb.add(InlineKeyboardButton(text="📰 Yangiliklar", callback_data="news"))
    kb.add(InlineKeyboardButton(text="❓ Yordam", callback_data="help"))
    
    kb.adjust(2)  # 2 buttons per row
    return kb.as_markup()


def help_keyboard() -> InlineKeyboardMarkup:
    """Help menu keyboard"""
    kb = InlineKeyboardBuilder()
    
    kb.add(InlineKeyboardButton(text="🔙 Orqaga", callback_data="back_to_menu"))
    kb.add(InlineKeyboardButton(text="💬 Support", url="https://t.me/nexus_bot_support"))
    kb.add(InlineKeyboardButton(text="⭐ GitHub", url="https://github.com/mb1uz/zor-bot"))
    
    kb.adjust(2)
    return kb.as_markup()


def ai_chat_keyboard() -> InlineKeyboardMarkup:
    """AI Chat menu"""
    kb = InlineKeyboardBuilder()
    
    kb.add(InlineKeyboardButton(text="🧠 AI Shaxsiyati", callback_data="ai_personality"))
    kb.add(InlineKeyboardButton(text="🗑️ Chat Tozalash", callback_data="clear_chat"))
    kb.add(InlineKeyboardButton(text="📋 Tarikh", callback_data="chat_history"))
    kb.add(InlineKeyboardButton(text="🔙 Orqaga", callback_data="back_to_menu"))
    
    kb.adjust(2)
    return kb.as_markup()


def personality_keyboard() -> InlineKeyboardMarkup:
    """AI Personality selector"""
    kb = InlineKeyboardBuilder()
    
    personalities = [
        ("😊 Do'stona", "personality_friendly"),
        ("💼 Professional", "personality_professional"),
        ("🎨 Ijodiy", "personality_creative"),
        ("📚 Ta'lim", "personality_educational"),
        ("😂 Hazil", "personality_humorous"),
    ]
    
    for text, data in personalities:
        kb.add(InlineKeyboardButton(text=text, callback_data=data))
    
    kb.add(InlineKeyboardButton(text="🔙 Orqaga", callback_data="back_to_ai"))
    kb.adjust(1)
    return kb.as_markup()


def games_keyboard() -> InlineKeyboardMarkup:
    """Games menu"""
    kb = InlineKeyboardBuilder()
    
    games = [
        ("🎮 2048", "game_2048"),
        ("❓ Trivia", "game_trivia"),
        ("👨 Hangman", "game_hangman"),
        ("🧠 Memory", "game_memory"),
        ("🎯 Quiz", "game_quiz"),
    ]
    
    for text, data in games:
        kb.add(InlineKeyboardButton(text=text, callback_data=data))
    
    kb.add(InlineKeyboardButton(text="🔙 Orqaga", callback_data="back_to_menu"))
    kb.adjust(2)
    return kb.as_markup()


def translate_languages_keyboard() -> InlineKeyboardMarkup:
    """Languages for translation"""
    kb = InlineKeyboardBuilder()
    
    languages = [
        ("🇺🇿 O'zbek", "lang_uz"),
        ("🇷🇺 Русский", "lang_ru"),
        ("🇬🇧 English", "lang_en"),
        ("🇹🇷 Türkçe", "lang_tr"),
        ("🇮🇳 हिन्दी", "lang_hi"),
        ("🇨🇳 中文", "lang_zh"),
        ("🇯🇵 日本語", "lang_ja"),
        ("🇰🇷 한국어", "lang_ko"),
        ("🇸🇦 العربية", "lang_ar"),
        ("🇫🇷 Français", "lang_fr"),
    ]
    
    for text, data in languages:
        kb.add(InlineKeyboardButton(text=text, callback_data=data))
    
    kb.add(InlineKeyboardButton(text="➕ Boshqa Tillar", callback_data="more_languages"))
    kb.add(InlineKeyboardButton(text="🔙 Orqaga", callback_data="back_to_menu"))
    kb.adjust(2)
    return kb.as_markup()


def settings_keyboard() -> InlineKeyboardMarkup:
    """Settings menu"""
    kb = InlineKeyboardBuilder()
    
    kb.add(InlineKeyboardButton(text="🌐 Til", callback_data="set_language"))
    kb.add(InlineKeyboardButton(text="🎨 Tema", callback_data="set_theme"))
    kb.add(InlineKeyboardButton(text="🤖 AI Shaxsiyati", callback_data="set_personality"))
    kb.add(InlineKeyboardButton(text="🔔 Bildirishnomalar", callback_data="set_notifications"))
    kb.add(InlineKeyboardButton(text="🔐 Maxfiylik", callback_data="set_privacy"))
    kb.add(InlineKeyboardButton(text="📊 Data", callback_data="set_data"))
    kb.add(InlineKeyboardButton(text="🔙 Orqaga", callback_data="back_to_menu"))
    
    kb.adjust(2)
    return kb.as_markup()


def crypto_keyboard() -> InlineKeyboardMarkup:
    """Crypto menu"""
    kb = InlineKeyboardBuilder()
    
    cryptos = [
        ("₿ Bitcoin", "crypto_btc"),
        ("Ξ Ethereum", "crypto_eth"),
        ("💎 Solana", "crypto_sol"),
        ("🔗 Cardano", "crypto_ada"),
        ("📊 Top 10", "crypto_top10"),
    ]
    
    for text, data in cryptos:
        kb.add(InlineKeyboardButton(text=text, callback_data=data))
    
    kb.add(InlineKeyboardButton(text="💱 Valyuta", callback_data="currency"))
    kb.add(InlineKeyboardButton(text="🔙 Orqaga", callback_data="back_to_menu"))
    kb.adjust(2)
    return kb.as_markup()


def confirm_keyboard() -> InlineKeyboardMarkup:
    """Confirmation keyboard"""
    kb = InlineKeyboardBuilder()
    
    kb.add(InlineKeyboardButton(text="✅ Ha", callback_data="confirm_yes"))
    kb.add(InlineKeyboardButton(text="❌ Yo'q", callback_data="confirm_no"))
    
    kb.adjust(2)
    return kb.as_markup()


def back_button_keyboard() -> InlineKeyboardMarkup:
    """Simple back button"""
    kb = InlineKeyboardBuilder()
    kb.add(InlineKeyboardButton(text="🔙 Orqaga", callback_data="back_to_menu"))
    return kb.as_markup()
