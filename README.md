# Твой первый Telegram AI Bot

Готовый шаблон Telegram-бота эксперт-ассистента с искусственным интеллектом, монетизацией через **Telegram Stars** и контролируемыми источниками данных.

Этот репозиторий содержит полный комплект: единую HTML-страницу гайда, исходный код бота, Docker-конфигурацию и инструкции по запуску.

---

## 📦 Что входит в комплект

| Компонент | Описание |
|-----------|----------|
| `index.html` | Единая HTML-страница гайда (тёмная тема, анимации, hover-эффекты, якорная навигация) |
| `assets/` | Стили (`style.css`) и скрипты (`app.js`) для страницы гайда |
| `bot_source/` | Полный исходный код Telegram-бота на Python |

---

## 🚀 Быстрый старт

### 1. Клонируй репозиторий

```bash
git clone https://github.com/icek888/TGBOTGUIDE.git
cd TGBOTGUIDE
```

### 2. Открой гайд

Просто кликни по `index.html` в проводнике — страница откроется в браузере локально, без хостинга.

### 3. Настрой и запусти бота

Перейди в папку с исходниками:

```bash
cd bot_source
cp .env.example .env
# отредактируй .env: BOT_TOKEN, OPENROUTER_API_KEY, DATABASE_URL и т.д.
```

Подними через Docker Compose:

```bash
docker compose up -d --build
docker compose logs -f bot
```

---

## 🧠 Архитектура

```
👤 Пользователь Telegram
        ↓
   🤖 aiogram Bot
        ↓
   🔐 AuthMiddleware
        ↓
   ⚡ Redis FSM    🐘 PostgreSQL
        ↓
   🧠 LLM API  ←  ⭐ Telegram Stars
```

### Стек технологий

- **Python 3.11+** + **aiogram 3.x**
- **PostgreSQL** + async SQLAlchemy
- **Redis** для FSM и кеша состояний
- **OpenRouter / Z.ai / Ollama Cloud** для LLM
- **Telegram Stars (XTR)** для монетизации
- **youtube-transcript-api** для суммаризации видео
- **feedparser** для RSS-дайджеста
- **Docker + Docker Compose** для деплоя

---

## ✨ Возможности

- **AI-ассистент** — отвечает на вопросы через OpenRouter / Z.ai / Ollama
- **Telegram Stars** — встроенная оплата без необходимости в мерчанте
- **YouTube-суммаризация** — шлёшь ссылку, получаешь краткий пересказ
- **RSS-новости** — дайджест из белого списка источников
- **Админ-панель** — управление пользователями, балансом и лимитами
- **Zero-Trust ready** — работает за Tailscale и проксируется через Nginx

---

## 📖 Структура репозитория

```
TGBOTGUIDE/
├── index.html              # Главная страница гайда
├── assets/
│   ├── style.css           # Тёмная тема + анимации
│   └── app.js              # Навигация, reveal, копирование кода
├── bot_source/             # Исходный код бота
│   ├── bot.py              # Точка входа
│   ├── db.py               # Модели базы данных
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── requirements.txt
│   ├── .env.example
│   ├── handlers/           # Обработчики команд
│   ├── services/           # LLM, баланс, новости, YouTube
│   └── middlewares/        # Авторизация
└── README.md               # Этот файл
```

---

## ⚙️ Системные требования

| Компонент | Минимум | Рекомендуется |
|-----------|---------|---------------|
| ОС | Ubuntu 22.04 / Win 10 / macOS 13 | Ubuntu 24.04 LTS |
| CPU | 1 ядро | 2+ ядра |
| RAM | 2 GB | 4 GB |
| Диск | 10 GB SSD | 20 GB SSD |
| Docker | 24.0+ | latest |
| Python | 3.10+ | 3.11–3.12 |

---

## 🔧 Настройка `.env`

```env
BOT_TOKEN=123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11
OPENROUTER_API_KEY=sk-or-v1-...
DATABASE_URL=postgresql+asyncpg://bot:bot@db:5432/botdb
REDIS_URL=redis://redis:6379/0
ADMIN_IDS=123456789
```

---

## 🐳 Docker Compose

```yaml
services:
  bot:
    build: .
    env_file: .env
    depends_on:
      - db
      - redis
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: bot
      POSTGRES_PASSWORD: bot
      POSTGRES_DB: botdb
  redis:
    image: redis:7-alpine
```

---

## 🛡️ Безопасность

- **Никогда не комитьте реальные токены** — используйте `.env`
- Держите бота за **Tailscale / VPN** или ограничьте доступ фаерволом
- Включите логирование Sysmon / Auditd для критичных машин
- Для production используйте **C/C++/Go** вместо Python там, где это критично

---

## 📝 Лицензия

MIT — используйте, модифицируйте и монетизируйте как хотите. Упоминание автора приветствуется.

---

**Автор:** [icek888](https://github.com/icek888) · Собрано с помощью [Hermes Agent](https://hermes-agent.nousresearch.com/)

**Репозиторий:** https://github.com/icek888/TGBOTGUIDE.git
