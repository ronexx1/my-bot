import asyncio
import logging
import os
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder

# --- ВСТАВЬ СВОИ ДАННЫЕ СЮДА ---
BOT_TOKEN = "8915704096:AAGmTV7SO5U1GD1v5kVPb78m80uEQn-Iqas"
ADMIN_ID = 8498346819
# --------------------------------

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# --- КЛАВИАТУРЫ ---
def main_menu():
builder = InlineKeyboardBuilder()
builder.button(text="👤 Профиль", callback_data="profile")
builder.button(text="🛒 Купить гайд", callback_data="buy_menu")
builder.button(text="🆘 Помощь", callback_data="help")
builder.adjust(1)
return builder.as_markup()

def tariffs_menu():
builder = InlineKeyboardBuilder()
builder.button(text="🥉 Гайд — 500₽", callback_data="tariff_buy")
builder.button(text="🥈 Гайд + поддержка — 800₽", callback_data="tariff_buy")
builder.button(text="🥇 Гайд + разбор — 1200₽", callback_data="tariff_buy")
builder.button(text="⬅️ Назад", callback_data="back")
builder.adjust(1)
return builder.as_markup()

# --- ОБРАБОТЧИКИ КНОПОК ---
@dp.message(Command("start"))
async def start_handler(message: types.Message):
text = (
"⚡️ <b>Добро пожаловать в бот «Оптимизация ПК»!</b>\n\n"
"Здесь ты можешь купить гайд по ускорению твоего компьютера.\n"
"Выбери действие ниже 👇"
)
await message.answer(text, reply_markup=main_menu(), parse_mode="HTML")

@dp.callback_query(F.data == "buy_menu")
async def buy_menu_handler(callback: types.CallbackQuery):
await callback.message.edit_text(
"🛒 <b>Выбери тариф:</b>\n\n"
"🥉 <b>Гайд — 500₽</b>\nPDF-гайд + чек-лист\n\n"
"🥈 <b>Гайд + поддержка — 800₽</b>\nГайд + вопросы 3 дня\n\n"
"🥇 <b>Гайд + разбор — 1200₽</b>\nГайд + разбор ПК по скринам",
reply_markup=tariffs_menu(),
parse_mode="HTML"
)

# ТУТ ЗАГЛУШКА ВМЕСТО ОПЛАТЫ
@dp.callback_query(F.data == "tariff_buy")
async def tariff_handler(callback: types.CallbackQuer
