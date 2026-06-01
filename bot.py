from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
import asyncio

TOKEN = "8720182997:AAHr9tRIxpAfsbs54T7u1zP1usDd7g9h4wE"

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())

SAVOLLAR = {
    "matematika": [
        {"savol": "log₂(128) = ?", "javoblar": ["5", "6", "7", "8"], "togri": "7"},
        {"savol": "∫2x dx = ?", "javoblar": ["x²+C", "2x²+C", "x+C", "2x+C"], "togri": "x²+C"},
        {"savol": "sin²x + cos²x = ?", "javoblar": ["0", "2", "1", "-1"], "togri": "1"},
        {"savol": "2³ × 2⁴ = ?", "javoblar": ["2⁶", "2⁷", "2¹²", "4⁷"], "togri": "2⁷"},
        {"savol": "Agar f(x) = x³, f'(x) = ?", "javoblar": ["x²", "2x", "3x²", "3x"], "togri": "3x²"},
        {"savol": "√144 + √81 = ?", "javoblar": ["20", "21", "22", "23"], "togri": "21"},
        {"savol": "5! = ?", "javoblar": ["60", "100", "120", "240"], "togri": "120"},
        {"savol": "Agar x² - 5x + 6 = 0, x = ?", "javoblar": ["1,6", "2,3", "3,4", "1,5"], "togri": "2,3"},
    ],
    "fizika": [
        {"savol": "Yorug'lik tezligi (m/s)?", "javoblar": ["2×10⁸", "3×10⁸", "4×10⁸", "3×10⁶"], "togri": "3×10⁸"},
        {"savol": "Nyutonning 2-qonuni?", "javoblar": ["F=mv", "F=ma", "F=m/a", "F=v/t"], "togri": "F=ma"},
        {"savol": "1 kVt = ? Vt", "javoblar": ["10", "100", "1000", "10000"], "togri": "1000"},
        {"savol": "Erkin tushish tezlanishi (m/s²)?", "javoblar": ["8.9", "9.8", "10.8", "11.8"], "togri": "9.8"},
        {"savol": "Ohm qonuni?", "javoblar": ["I=UR", "I=U/R", "I=R/U", "U=IR²"], "togri": "I=U/R"},
        {"savol": "Kinetik energiya formulasi?", "javoblar": ["E=mgh", "E=mv", "E=mv²/2", "E=Ft"], "togri": "E=mv²/2"},
        {"savol": "1 atm = ? Pa", "javoblar": ["101325", "100000", "103255", "110325"], "togri": "101325"},
        {"savol": "Elektr quvvati formulasi?", "javoblar": ["P=U/I", "P=UI", "P=I/U", "P=U²I"], "togri": "P=UI"},
    ],
    "kimyo": [
        {"savol": "Suvning kimyoviy formulasi?", "javoblar": ["HO", "H²O", "H2O", "HO2"], "togri": "H2O"},
        {"savol": "Natriyning atom raqami?", "javoblar": ["10", "11", "12", "13"], "togri": "11"},
        {"savol": "CO2 nima gaz?", "javoblar": ["Kislorod", "Azot", "Karbonat angidrid", "Vodorod"], "togri": "Karbonat angidrid"},
        {"savol": "Avogadro soni?", "javoblar": ["6.02×10²³", "6.02×10²²", "3.01×10²³", "9.03×10²³"], "togri": "6.02×10²³"},
        {"savol": "pH neytral eritmada?", "javoblar": ["0", "7", "14", "1"], "togri": "7"},
        {"savol": "Eng yengil element?", "javoblar": ["Geliy", "Litiy", "Vodorod", "Neon"], "togri": "Vodorod"},
        {"savol": "NaCl nima?", "javoblar": ["Shakar", "Osh tuzi", "Soda", "Sirka"], "togri": "Osh tuzi"},
        {"savol": "Kislorodning valentligi?", "javoblar": ["1", "2", "3", "4"], "togri": "2"},
    ],
    "tarix": [
        {"savol": "Amir Temur qachon tug'ilgan?", "javoblar": ["1326", "1336", "1346", "1356"], "togri": "1336"},
        {"savol": "Mustaqillik qachon e'lon qilindi?", "javoblar": ["1990", "1991", "1992", "1993"], "togri": "1991"},
        {"savol": "Buyuk ipak yo'li qayerdan o'tgan?", "javoblar": ["Hindiston", "O'rta Osiyo", "Afrika", "Evropa"], "togri": "O'rta Osiyo"},
        {"savol": "Samarqand qachon asos solingan?", "javoblar": ["Mil.avv VII asr", "Mil.avv V asr", "Mil I asr", "IV asr"], "togri": "Mil.avv VII asr"},
        {"savol": "Birinchi jahon urushi boshlangan yil?", "javoblar": ["1912", "1913", "1914", "1915"], "togri": "1914"},
        {"savol": "Ikkinchi jahon urushi tugagan yil?", "javoblar": ["1943", "1944", "1945", "1946"], "togri": "1945"},
        {"savol": "Al-Xorazmiy qaysi sohada mashhur?", "javoblar": ["Tibbiyot", "Matematika", "Astronomiya", "Falsafa"], "togri": "Matematika"},
        {"savol": "Temuriylar davlati poytaxti?", "javoblar": ["Buxoro", "Xiva", "Samarqand", "Toshkent"], "togri": "Samarqand"},
    ]
}

class TestState(StatesGroup):
    jarayonda = State()

@dp.message(CommandStart())
async def start(message: Message):
    builder = InlineKeyboardBuilder()
    builder.button(text="📐 Matematika", callback_data="fan_matematika")
    builder.button(text="⚗️ Kimyo", callback_data="fan_kimyo")
    builder.button(text="🌍 Tarix", callback_data="fan_tarix")
    builder.button(text="🔬 Fizika", callback_data="fan_fizika")
    builder.adjust(2)
    await message.answer(
        "Salom! Maktab Test Botiga xush kelibsiz! 🎓\n\n"
        "Qaysi fandan test ishlaylik?",
        reply_markup=builder.as_markup()
    )

async def savol_yuborish(message, state, savollar, index):
    savol = savollar[index]
    builder = InlineKeyboardBuilder()
    for javob in savol["javoblar"]:
        builder.button(text=javob, callback_data=f"javob_{javob}")
    builder.adjust(2)
    await message.answer(
        f"📝 Savol {index+1}/{len(savollar)}:\n\n{savol['savol']}",
        reply_markup=builder.as_markup()
    )

@dp.callback_query(F.data.startswith("fan_"))
async def fan_tanlandi(call: CallbackQuery, state: FSMContext):
    fan = call.data.split("_")[1]
    if fan not in SAVOLLAR:
        await call.message.answer("⚠️ Bu fan uchun hozircha savollar yo'q!")
        await call.answer()
        return
    savollar = SAVOLLAR[fan]
    await state.set_state(TestState.jarayonda)
    await state.update_data(savollar=savollar, index=0, togri=0)
    await savol_yuborish(call.message, state, savollar, 0)
    await call.answer()

@dp.callback_query(F.data.startswith("javob_"), TestState.jarayonda)
async def javob_qabul(call: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    savollar = data["savollar"]
    index = data["index"]
    togri = data["togri"]
    tanlangan = call.data.replace("javob_", "", 1)

    if tanlangan == savollar[index]["togri"]:
        togri += 1
        await call.message.answer("✅ To'g'ri!")
    else:
        await call.message.answer(f"❌ Noto'g'ri! To'g'ri javob: {savollar[index]['togri']}")

    index += 1
    if index < len(savollar):
        await state.update_data(index=index, togri=togri)
        await savol_yuborish(call.message, state, savollar, index)
    else:
        await call.message.answer(
            f"🏁 Test yakunlandi!\n\n"
            f"✅ To'g'ri: {togri}/{len(savollar)}\n"
            f"⭐ Natija: {int(togri/len(savollar)*100)}%"
        )
        await state.clear()
    await call.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
