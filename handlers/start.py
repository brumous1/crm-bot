from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from keyboards import main_menu

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"🐾 Привет, {message.from_user.first_name}!\n\n"
        "Вы написали в <b>ВетКлинику «Лапки»</b>.\n\n"
        "Оставьте заявку — мы свяжемся с вами в течение 15 минут "
        "и запишем на удобное время.",
        reply_markup=main_menu()
    )


@router.message(F.text == "📞 Контакты")
async def contacts(message: Message):
    await message.answer(
        "📍 <b>ВетКлиника «Лапки»</b>\n\n"
        "🏠 Адрес: ул. Пушкина, 42\n"
        "📞 Телефон: +7 (999) 123-45-67\n"
        "🕐 Режим работы: Пн–Сб 10:00–18:00\n\n"
        "Или оставьте заявку прямо здесь — перезвоним!"
    )


@router.message(F.text == "ℹ️ О клинике")
async def about(message: Message):
    await message.answer(
        "🏥 <b>ВетКлиника «Лапки»</b>\n\n"
        "Работаем с 2015 года. Более 5000 довольных пациентов.\n\n"
        "🩺 <b>Наши услуги:</b>\n"
        "• Осмотр и диагностика\n"
        "• Вакцинация\n"
        "• Хирургия\n"
        "• Стрижка и грумминг\n"
        "• Лабораторные анализы\n"
        "• Вызов на дом\n\n"
        "💛 Мы относимся к каждому питомцу как к своему!"
    )
