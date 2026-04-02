from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from dotenv import load_dotenv
import os
from keyboards import pet_types_kb, confirm_kb, main_menu
from database import save_application

load_dotenv()

router = Router()


class AppFSM(StatesGroup):
    choosing_pet = State()
    entering_problem = State()
    entering_name = State()
    entering_phone = State()
    confirming = State()


@router.message(F.text == "📝 Оставить заявку")
async def start_app(message: Message, state: FSMContext):
    await state.set_state(AppFSM.choosing_pet)
    await message.answer(
        "🐾 <b>Новая заявка</b>\n\nКакое животное нуждается в помощи?",
        reply_markup=pet_types_kb()
    )


@router.callback_query(AppFSM.choosing_pet, F.data.startswith("pet_"))
async def choose_pet(callback: CallbackQuery, state: FSMContext):
    pet_type = callback.data.replace("pet_", "")
    await state.update_data(pet_type=pet_type)
    await callback.message.edit_text(
        f"Выбрано: <b>{pet_type}</b>\n\n"
        "📝 Опишите проблему или симптомы питомца:"
    )
    await state.set_state(AppFSM.entering_problem)


@router.message(AppFSM.entering_problem)
async def enter_problem(message: Message, state: FSMContext):
    await state.update_data(problem=message.text)
    await message.answer("👤 Введите ваше имя:")
    await state.set_state(AppFSM.entering_name)


@router.message(AppFSM.entering_name)
async def enter_name(message: Message, state: FSMContext):
    await state.update_data(owner_name=message.text)
    await message.answer("📞 Введите ваш номер телефона:")
    await state.set_state(AppFSM.entering_phone)


@router.message(AppFSM.entering_phone)
async def enter_phone(message: Message, state: FSMContext):
    await state.update_data(phone=message.text)
    data = await state.get_data()
    await message.answer(
        f"📋 <b>Проверьте заявку:</b>\n\n"
        f"🐾 Животное: <b>{data['pet_type']}</b>\n"
        f"📝 Проблема: {data['problem']}\n"
        f"👤 Имя: <b>{data['owner_name']}</b>\n"
        f"📞 Телефон: <b>{data['phone']}</b>\n\n"
        "Всё верно? Мы перезвоним в течение 15 минут.",
        reply_markup=confirm_kb()
    )
    await state.set_state(AppFSM.confirming)


@router.callback_query(AppFSM.confirming, F.data == "app_confirm")
async def confirm_app(callback: CallbackQuery, state: FSMContext, bot: Bot):
    data = await state.get_data()

    app_id = await save_application(
        user_id=callback.from_user.id,
        username=callback.from_user.username,
        owner_name=data["owner_name"],
        phone=data["phone"],
        pet_type=data["pet_type"],
        problem=data["problem"]
    )

    await callback.message.edit_text(
        f"✅ <b>Заявка #{app_id} принята!</b>\n\n"
        "Мы свяжемся с вами в течение 15 минут.\n\n"
        "📞 Если срочно — звоните: +7 (999) 123-45-67"
    )
    await callback.message.answer("Главное меню:", reply_markup=main_menu())

    # Уведомление администратору
    admin_id = os.getenv("ADMIN_ID")
    if admin_id:
        tg_link = f"@{callback.from_user.username}" if callback.from_user.username else str(callback.from_user.id)
        await bot.send_message(
            int(admin_id),
            f"🔔 <b>Новая заявка #{app_id}</b>\n\n"
            f"🐾 Животное: {data['pet_type']}\n"
            f"📝 Проблема: {data['problem']}\n"
            f"👤 Имя: {data['owner_name']}\n"
            f"📞 Телефон: {data['phone']}\n"
            f"💬 Telegram: {tg_link}"
        )

    await state.clear()


@router.callback_query(AppFSM.confirming, F.data == "app_cancel")
async def cancel_app(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.edit_text("❌ Заявка отменена.")
    await callback.message.answer("Главное меню:", reply_markup=main_menu())
