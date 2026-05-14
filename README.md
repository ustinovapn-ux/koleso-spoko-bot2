# Колесо спокойствия — Telegram bot

## Render settings
Build command:
```
pip install -r requirements.txt
```
Start command:
```
gunicorn app:app
```
Environment variables:
- BOT_TOKEN = token from BotFather

After deploy, open:
```
https://api.telegram.org/botYOUR_TOKEN/setWebhook?url=https://YOUR_RENDER_URL/YOUR_TOKEN
```
