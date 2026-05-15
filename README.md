<!-- HEADING -->
<div align="center">

# 🤖 NEXUS BOT - Dunyoda Birinchi AI Bot

### Advanced Telegram Bot with AI, Multi-modal Processing & 30+ Features

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![aiogram](https://img.shields.io/badge/aiogram-3.3-green.svg)](https://github.com/aiogram/aiogram)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-API-orange.svg)](https://deepmind.google/technologies/gemini/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[English](#-features) | [O'zbek](#-xususiyatlar)

</div>

---

## 🌟 Features / Xususiyatlar

### 🧠 AI & Processing
- **Google Gemini AI Integration** - Advanced conversational AI
- **Multi-modal Processing** - Image, text, and audio analysis
- **Personal Memory** - Individual context for each user
- **Smart Responses** - Context-aware intelligent replies

### 🎨 Creative Tools
- **Image Generation** - DALL-E / Stable Diffusion integration
- **Image Analysis** - Vision capabilities
- **Text Styling** - Advanced formatting options

### 💬 Communication
- **Voice Processing** - Speech to text & text to speech
- **30+ Language Translation** - Real-time multilingual support
- **Chat History** - Conversation tracking and management

### 📊 Information & Analytics
- **Real-time Web Search** - Current information retrieval
- **Crypto & Currency Rates** - Live market data
- **News Aggregator** - 30+ news sources
- **User Statistics** - Activity tracking and analytics

### 📅 Productivity
- **Smart Calendar** - Task and event management
- **Task Reminders** - Automated notifications
- **Priority Management** - Task organization system

### 🎮 Entertainment
- **Mini Games** - 2048, Trivia, Hangman, Memory, Quiz
- **Game Statistics** - Performance tracking

### 🔐 Security
- **End-to-End Encryption** - Private data protection
- **User Privacy** - Data security guarantees
- **Custom Personalities** - AI behavior customization

---

## 🚀 Quick Start

### Prerequisites
```bash
Python 3.9+
pip (Python package manager)
```

### Installation

1. **Clone repository:**
```bash
git clone https://github.com/mb1uz/zor-bot.git
cd zor-bot
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Setup environment variables:**
```bash
cp .env.example .env
```

Edit `.env` and add your API keys:
```
TELEGRAM_BOT_TOKEN=your_bot_token
GEMINI_API_KEY=your_gemini_key
STABILITY_API_KEY=your_stability_key
# ... other API keys
```

5. **Run the bot:**
```bash
python main.py
```

---

## 📝 Configuration

### Required API Keys
| Service | Purpose | Link |
|---------|---------|------|
| Telegram | Bot API | [Get Token](https://t.me/botfather) |
| Google Gemini | AI Responses | [Get API](https://makersuite.google.com/app/apikey) |
| Stability AI | Image Generation | [Get API](https://platform.stability.ai) |
| SerpAPI | Web Search | [Get API](https://serpapi.com) |
| Google Cloud | Text-to-Speech | [Get Credentials](https://cloud.google.com) |

---

## 🛠️ Project Structure

```
zor-bot/
├── main.py                 # Main bot entry point
├── config.py               # Configuration settings
├── requirements.txt        # Project dependencies
├── .env.example            # Environment variables template
│
├── app/
│   ├── handlers/           # Command & callback handlers
│   ├── services/           # API services (Gemini, images, etc)
│   ├── database/           # Database models & connections
│   ├── keyboards/          # Inline & reply keyboards
│   └── utils/              # Helper functions & logging
│
└── logs/                   # Bot activity logs
```

---

## 🎮 Available Commands

```
/start      - Start the bot
/menu       - Show main menu
/help       - Show help information
/clear      - Clear chat history
/stats      - Show user statistics
/settings   - Open settings
/feedback   - Send feedback
```

---

## 🔌 API Integration

### Google Gemini
```python
from app.services.gemini_service import gemini_service

response = await gemini_service.generate_response(
    user_id=123456,
    prompt="Your question here"
)
```

### Database Usage
```python
from app.database.db import SessionLocal
from app.database.models import User

db = SessionLocal()
user = db.query(User).filter(User.telegram_id == 123456).first()
db.close()
```

---

## 📚 Documentation

For detailed documentation, see [DOCS.md](DOCS.md)

### Features in Development
- [ ] Video processing
- [ ] Real-time voice calls
- [ ] Advanced analytics dashboard
- [ ] Blockchain integration
- [ ] Advanced gaming features

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**mb1uz** - [@mb1uz](https://github.com/mb1uz)

---

## 🙏 Acknowledgments

- Google Gemini AI
- aiogram framework
- Telegram Bot API
- All amazing contributors

---

## 📞 Support

- 🐛 Report bugs: [Issues](https://github.com/mb1uz/zor-bot/issues)
- 💬 Discussions: [Discussions](https://github.com/mb1uz/zor-bot/discussions)
- 📧 Email: mb1uz@example.com
- 🔗 Telegram: [@nexus_bot_support](https://t.me/nexus_bot_support)

---

<div align="center">

**Made with ❤️ by mb1uz**

⭐ If you like this project, please give it a star!

</div>
