import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, executor, types
import wikipedia as wk

import knopka as knk

API_TOKEN = os.environ.get("WIKI_BOT_TOKEN", "").strip()
if not API_TOKEN:
    raise SystemExit("Set WIKI_BOT_TOKEN before starting the bot.")

logging.basicConfig(level=logging.INFO)
wk.set_user_agent("WikiBot/1.0 (https://github.com/Abdulbosit1215/Wiki_bot)")
bot = Bot(token=API_TOKEN)
db = Dispatcher(bot)
LANGUAGES = {
    "uz": ("uz", "Mavzu yuboring. Masalan, Toshkent."),
    "ru": ("ru", "Отправьте тему, например Ташкент."),
    "eng": ("en", "Send a topic such as Tashkent."),
}
language_by_user = {}
lookup_lock = asyncio.Lock()


@db.message_handler(commands=["start"])
async def start(message: types.Message):
    await message.answer(
        f"Assalomu alaykum, {message.from_user.first_name}! Tilni tanlang.",
        reply_markup=knk.Natija,
    )


@db.callback_query_handler(lambda query: query.data in LANGUAGES)
async def choose_language(query: types.CallbackQuery):
    code, prompt = LANGUAGES[query.data]
    language_by_user[query.from_user.id] = code
    await query.answer()
    await query.message.answer(prompt)


@db.message_handler(content_types=types.ContentTypes.TEXT)
async def lookup(message: types.Message):
    language = language_by_user.get(message.from_user.id, "uz")
    try:
        # The wikipedia package shares its language setting across requests.
        async with lookup_lock:
            wk.set_lang(language)
            summary = await asyncio.to_thread(wk.summary, message.text, sentences=3)
    except wk.exceptions.DisambiguationError as error:
        summary = " / ".join(error.options[:5])
    except wk.exceptions.PageError:
        summary = "Bu mavzuga oid maqola yo‘q."
    except Exception:
        summary = "Wikipedia javob bermadi. Keyinroq urinib ko‘ring."
    await message.answer(summary[:4000] or "Bu mavzuga oid maqola yo‘q.")


if __name__ == "__main__":
    executor.start_polling(db)
