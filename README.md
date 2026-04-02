# 📋 CRM Bot

> Telegram-бот для приёма заявок от клиентов + веб-админка для управления

![Preview](screenshots/preview.png)

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![aiogram](https://img.shields.io/badge/aiogram-3.13-2CA5E0?style=flat&logo=telegram&logoColor=white)](https://aiogram.dev)
[![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com)

---

## Что умеет

- **Форма заявки** — тип животного → описание проблемы → имя → телефон
- **7 типов животных** — Кошка, Собака, Грызун, Птица, Рептилия, Рыба, Другое
- **Уведомление** — при новой заявке администратор сразу получает сообщение в Telegram
- **Веб-админка** — таблица всех заявок с фильтрами и сменой статуса
- **Статусы заявок** — 🆕 Новая / 🔄 В работе / ✅ Закрыта
- **SQLite** — все заявки хранятся локально

---

## Как устроен

```
crm_bot/
├── bot.py                    # Telegram-бот
├── database.py               # SQLite: заявки, статусы
├── keyboards.py              # Типы животных, подтверждение
├── handlers/
│   ├── start.py              # /start, контакты, о клинике
│   └── application.py       # FSM форма заявки + уведомление
├── admin/
│   ├── app.py                # Flask веб-админка (порт 5001)
│   └── templates/
│       └── index.html        # Дашборд заявок
├── .env.example
└── requirements.txt
```

---

## Быстрый старт

```bash
git clone https://github.com/brumous1/crm-bot
cd crm-bot

pip install -r requirements.txt

cp .env.example .env
# Вставьте токен от @BotFather
# Вставьте свой Telegram ID (узнать у @userinfobot) в ADMIN_ID

# Запустить бота
python bot.py

# Запустить веб-админку (в отдельном терминале)
python admin/app.py
```

Веб-админка открывается на `http://localhost:5001`

---

## Стек

| Технология | Зачем |
|-----------|-------|
| `aiogram 3.13` | Telegram Bot API |
| `FSM` | Пошаговая форма заявки |
| `aiosqlite` | Асинхронная SQLite база |
| `Flask 3.0` | Веб-интерфейс администратора |
| `python-dotenv` | Конфигурация через .env |

---

## Веб-админка

Доступна по адресу `http://localhost:5001` после запуска `admin/app.py`.

- Список всех заявок с сортировкой по дате
- Фильтр по статусу (все / новые / в работе / закрытые)
- Смена статуса прямо в таблице
- Счётчики по каждому статусу

---

## Флоу заявки

```
Клиент → /start
  → 📝 Оставить заявку
    → Выбирает тип животного (кнопки)
    → Описывает проблему (текст)
    → Вводит имя
    → Вводит телефон
    → Подтверждает
  → ✅ Заявка #N принята!

Администратор → получает уведомление в Telegram с данными клиента
Администратор → открывает http://localhost:5001 → меняет статус
```

---

*Часть портфолио — [github.com/brumous1](https://github.com/brumous1)*
