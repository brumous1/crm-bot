from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton


def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📝 Оставить заявку")],
            [KeyboardButton(text="📞 Контакты"), KeyboardButton(text="ℹ️ О клинике")],
        ],
        resize_keyboard=True
    )


def pet_types_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🐱 Кошка", callback_data="pet_Кошка")],
        [InlineKeyboardButton(text="🐶 Собака", callback_data="pet_Собака")],
        [InlineKeyboardButton(text="🐭 Грызун", callback_data="pet_Грызун")],
        [InlineKeyboardButton(text="🦜 Птица", callback_data="pet_Птица")],
        [InlineKeyboardButton(text="🦎 Рептилия", callback_data="pet_Рептилия")],
        [InlineKeyboardButton(text="🐠 Рыба", callback_data="pet_Рыба")],
        [InlineKeyboardButton(text="🐾 Другое", callback_data="pet_Другое")],
    ])


def confirm_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Отправить", callback_data="app_confirm"),
            InlineKeyboardButton(text="❌ Отмена", callback_data="app_cancel"),
        ]
    ])
