from aiogram import Bot, Dispatcher, F
import asyncio
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton,InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery 


TOKEN = "7989983206:AAF0pC1D5DXILkoyAcOM3_mt8lmRfz4ZBbE"
bot = Bot(token=TOKEN)
dp = Dispatcher()

#1
@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Assalomu alaykum! Media botga xush kelibsiz.")

#2
@dp.message(F.text)
async def text_check(message:Message):
    if F.text==F.text:
        await message.answer("Siz text yubordingiz")
    else:
        await message.answer("Siz text yubormadingiz iltimos text yuboring!")

#3
@dp.message(F.photo)
async def return_text(message: Message):
    await message.answer("Siz rasm tawadingiz")
    photo_id = message.photo[-1].file_id
    await message.answer_photo(photo=photo_id)

@dp.message(F.audio)
async def return_text(message: Message):
    await message.answer("Siz audio tawadingiz")
    audio_id = message.audio.file_id
    await message.answer_audio(audio=audio_id)

@dp.message(F.voice)
async def return_text(message: Message):
    await message.answer("Siz voice tawadingiz")
    voice_id = message.voice.file_id
    await message.answer_voice(voice=voice_id)

@dp.message(F.video)
async def return_text(message: Message):
    await message.answer("Siz voice tawadingiz")
    video_id = message.video.file_id
    await message.answer_video(video=video_id)

#4
@dp.message(F.text)
async def start(message: Message):
    await message.reply("Bu reply bilan yozildi")
    await message.answer("Bu await bilan qowimcha xabar yozdi")

#5
menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Rasm"),
            KeyboardButton(text="Audio")
        ],
        [
            KeyboardButton(text="Voice")
        ],
    ],
    resize_keyboard=True
)


async def main():
    print("Bot is start...")
    await dp.start_polling(bot)

if __name__=='__main__':
    asyncio.run(main())