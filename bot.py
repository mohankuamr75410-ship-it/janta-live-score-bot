Your token was replaced with a new one. You can use this token to access HTTP API:
8379739643:AAEA4rJ0IafG3bIWBWtemf3L2_ngXU2arbc Python code
import os
import json
import urllib.request
import urllib.parse
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# =====================================================
# TELEGRAM BOT TOKEN
# =====================================================
# Yahan apna NAYA BotFather token paste karein.
BOT_TOKEN = os.getenv("BOT_TOKEN", "PASTE_NEW_TOKEN_HERE")


# =====================================================
# GET LIVE CRICKET MATCHES
# =====================================================
def get_live_matches():
    url = "https://hs-consumer-api.espncricinfo.com/v1/pages/matches/live?lang=en"

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        data = json.loads(response.read().decode("utf-8"))

    matches = []

    for match in data.get("matches", []):
        try:
            team1 = match.get("team1", {}).get("team", {}).get("longName", "")
            team2 = match.get("team2", {}).get("team", {}).get("longName", "")

            score1 = match.get("team1", {}).get("score", "")
            score2 = match.get("team2", {}).get("score", "")

            status = match.get("statusText", "")

            if team1 or team2:
                matches.append(
                    f"🏏 {team1} vs {team2}\n"
                    f"📊 {score1}  |  {score2}\n"
                    f"🔴 {status}"
                )
        except Exception:
            continue

    return matches


# =====================================================
# /START
# =====================================================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "🏏 *Janta Live Score Bot*\n\n"
        "Welcome! Cricket live scores ke liye command use karein.\n\n"
        "📊 /score - Live cricket scores\n"
        "ℹ️ /help - Help"
    )

    await update.message.reply_text(
        message,
        parse_mode="Markdown"
    )


# =====================================================
# /HELP
# =====================================================
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "🏏 *Janta Live Score Bot Help*\n\n"
        "/start - Bot start karein\n"
        "/score - Live cricket scores dekhein\n"
        "/help - Help menu"
    )

    await update.message.reply_text(
        message,
        parse_mode="Markdown"
    )


# =====================================================
# /SCORE
# =====================================================
async def score(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "⏳ Live cricket scores check kar raha hoon..."
    )

    try:
        matches = get_live_matches()

        if not matches:
            await update.message.reply_text(
                "🏏 Abhi koi live cricket match nahi mila."
            )
            return

        message = "🏏 *LIVE CRICKET SCORES*\n\n"

        for match in matches[:10]:
            message += match + "\n\n"

        message += "🔄 Dobara check karne ke liye /score bhejein."

        await update.message.reply_text(
            message,
            parse_mode="Markdown"
        )

    except Exception as error:
        print("Error:", error)

        await update.message.reply_text(
            "❌ Live score abhi load nahi ho pa raha.\n"
            "Thodi der baad /score dobara try karein."
        )


# =====================================================
# MAIN
# =====================================================
def main():

    if BOT_TOKEN == "PASTE_NEW_TOKEN_HERE":
        print("ERROR: BOT_TOKEN set nahi hai.")
        return

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("score", score))

    print("Janta Live Score Bot started...")

    app.run_polling()


if __name__ == "__main__":
    main()
