import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())

class Registration(StatesGroup):
    nom = State()
    post_nom = State()
    password = State()

@dp.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    await message.answer("Bienvenue ! Entrez votre Nom :")
    await state.set_state(Registration.nom)

@dp.message(Registration.nom)
async def get_nom(message: types.Message, state: FSMContext):
    await state.update_data(nom=message.text)
    await message.answer("Entrez votre Post-Nom :")
    await state.set_state(Registration.post_nom)

@dp.message(Registration.post_nom)
async def get_post_nom(message: types.Message, state: FSMContext):
    await state.update_data(post_nom=message.text)
    await message.answer("Choisissez votre mot de passe :")
    await state.set_state(Registration.password)

@dp.message(Registration.password)
async def final_reg(message: types.Message, state: FSMContext):
    data = await state.get_data()
    await message.answer(
        "✅ Inscription enregistrée !\n\n"
        "💰 Veuillez envoyer 20$ sur le numéro **0966178640**, puis envoyez la capture d'écran de la transaction ici.",
        parse_mode="Markdown"
    )
    if ADMIN_ID:
        await bot.send_message(ADMIN_ID, f"Nouvelle inscription : {data['nom']} {data['post_nom']} (ID: {message.from_user.id})")
    await state.clear()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
  
