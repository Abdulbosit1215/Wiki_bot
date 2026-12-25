# Wiki Bot

Ask for a Wikipedia summary in a Telegram chat. Choose Uzbek, Russian or English, then send a topic. The bot requests the first three sentences and offers a few article titles if the topic is ambiguous.

**Try it in Uzbek** · Send `/start`, choose **O‘zbek tili** and type `Toshkent`. Send `/start` again to change your language.

**O‘zbekcha** · Telegramda Vikipediya maqolasining qisqacha mazmunini o‘qing. Tilni tanlang va mavzu nomini yuboring.

## Run locally

Use Python 3.11 and a bot you control. From the repository root, install the dependencies in a virtual environment.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

In PowerShell, activate with `.\.venv\Scripts\Activate.ps1` in place of the `source` command.

Set `WIKI_BOT_TOKEN` in the process environment using your secret manager. You can get a token from [BotFather](https://t.me/BotFather). Keep it out of the repository.

```sh
python Wikipedia_bot.py
```

## How the lookup works

[The keyboard](knopka.py) sends a language choice to the [bot](Wikipedia_bot.py). Each user’s selection lasts until the process restarts. The default is Uzbek. The bot sends the topic text to Wikipedia for lookup, so use public topics.

Run `python -m unittest -v` to check language selection and a sample lookup offline. The test uses simulated Telegram and Wikipedia responses.

[More projects](https://abdulbosit1215.github.io/#more) · [GitHub Discussions](https://github.com/Abdulbosit1215/abdulbosit1215.github.io/discussions/3)
