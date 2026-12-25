import os
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

with patch.dict(os.environ, WIKI_BOT_TOKEN="1:offline"):
    import Wikipedia_bot as app


class WikiTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        app.language_by_user.clear()

    async def test_language_and_summary(self):
        user = SimpleNamespace(id=7, first_name="Aziza")
        msg = SimpleNamespace(from_user=user, text="Tashkent", answer=AsyncMock())
        await app.start(msg)
        keyboard = msg.answer.await_args.kwargs["reply_markup"]
        buttons = {btn.callback_data for row in keyboard.inline_keyboard for btn in row}
        self.assertEqual(buttons, set(app.LANGUAGES))
        query = SimpleNamespace(data="eng", from_user=user, answer=AsyncMock(), message=msg)
        await app.choose_language(query)
        query.answer.assert_awaited_once()
        with (
            patch.object(app.wk, "set_lang") as lang,
            patch.object(app.wk, "summary", return_value="Example") as summary,
        ):
            await app.lookup(msg)
            lang.assert_called_with("en")
            summary.assert_called_once_with("Tashkent", sentences=3)
            msg.answer.assert_awaited_with("Example")
            msg.from_user.id = 8
            await app.lookup(msg)
            lang.assert_called_with("uz")

    async def test_ambiguous_and_missing_topics(self):
        msg = SimpleNamespace(from_user=SimpleNamespace(id=12), text="Test", answer=AsyncMock())
        ambiguous = app.wk.exceptions.DisambiguationError("Test", ["First", "Second"])
        missing = app.wk.exceptions.PageError("Test")
        with (
            patch.object(app.wk, "set_lang"),
            patch.object(app.wk, "summary", side_effect=[ambiguous, missing]),
        ):
            await app.lookup(msg)
            msg.answer.assert_awaited_with("First / Second")
            await app.lookup(msg)
            msg.answer.assert_awaited_with("Bu mavzuga oid maqola yo‘q.")
