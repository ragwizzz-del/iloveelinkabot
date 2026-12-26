# iloveelinkabot

Telegram-бот + секретная страница с анимированным сердцем.

## 1. Подготовка
1. Создай бота через @BotFather командой `/newbot`.
2. Сохрани токен. Не публикуй его и никому не отправляй.
3. В настройках хостинга добавь переменные:
   - `BOT_TOKEN` — токен от BotFather
   - `PUBLIC_URL` — публичный HTTPS-адрес этого приложения (например, адрес Render)

## 2. Запуск локально
Требуется Python 3.10+.

```bash
pip install -r requirements.txt
export BOT_TOKEN="твой_токен"
export PUBLIC_URL="https://твой-публичный-домен"
python app.py
```

На Windows PowerShell вместо `export`:
```powershell
$env:BOT_TOKEN="твой_токен"
$env:PUBLIC_URL="https://твой-публичный-домен"
python app.py
```

Открой бота в Telegram и нажми Start.

## 3. Размещение
Загрузи содержимое проекта в GitHub и создай Web Service на Render:
- Build Command: `pip install -r requirements.txt`
- Start Command: `python app.py`
- Добавь `BOT_TOKEN` и `PUBLIC_URL` в Environment.
- После получения публичного HTTPS-адреса Render укажи его в `PUBLIC_URL` и перезапусти сервис.

Бесплатные тарифы хостингов могут засыпать или иметь ограничения; для постоянной работы проверь условия выбранного тарифа.

## Безопасность
Не вставляй токен в исходный код, GitHub или публичные сообщения. Если токен случайно раскрыт, отзови его через @BotFather командой `/revoke` и используй новый.

