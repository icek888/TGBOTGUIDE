# Telegram AI Bot + Hermes + Stars

Готовый шаблон Telegram-бота с AI, оплатой звёздами и контролируемыми источниками данных (YouTube, RSS).

## Быстрый старт

1. Скопируйте `.env.example` в `.env` и заполните:
   - `BOT_TOKEN` — от @BotFather
   - `OPENROUTER_API_KEY` — от OpenRouter
   - `ADMIN_IDS` — ваш Telegram ID

2. Включите Telegram Payments у бота в @BotFather → Payments → Telegram Stars.

3. Запустите:
   ```bash
   docker compose up -d --build
   ```

4. Команды:
   - `/start` — профиль и баланс
   - `/ask <вопрос>` — AI-ответ
   - `/summarize <video_id или ссылка>` — суммаризация YouTube
   - `/news` — дайджест RSS
   - `/buy` — пополнить Stars
   - `/stats` — админ-статистика

## Hermes-задачи для разработчика

Пример cron-задачи для мониторинга (не публикуйте API-ключи в plaintext):

```yaml
- name: bot-health-check
  schedule: "*/5 * * * *"
  script: |
    curl -f http://localhost:8080/health || \
    docker compose -f /opt/bot/docker-compose.yml restart bot
```

## Безопасность

- Произвольные URL пользователя не принимаются.
- Источники данных только из белого списка.
- API-ключи только в `.env`, никогда в коде.
- Rate limit и логирование каждого запроса.

## Лицензия

Для использования в составе инфопродукта. Используйте как базу, модифицируйте под свою нишу.
