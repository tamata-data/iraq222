# main.py
import telebot

# The bot token is directly assigned to the variable.
BOT_TOKEN = "7965660047:AAFa0UFYuKTZL5OdVTuDNDqvYNGTrQTvCBU"

# Initialize the bot
bot = telebot.TeleBot(BOT_TOKEN)

# Define the handler for the /start command
@bot.message_handler(commands=['start'])
def send_welcome(message):
    """
    Sends a welcome message to the user when the /start command is used.
    """
    bot.reply_to(message, "مرحباً! أنا بوت تجريبي.")

# Start the bot
def main():
    """
    Starts the bot in a polling loop.
    """
    print("Bot is running...")
    bot.infinity_polling()

if __name__ == "__main__":
    main()
