from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes # ContextTypes → Provides the context for the message or chat, like info about who sent it, what chat it came from, etc.
from telegram.ext import MessageHandler, filters
from telegram.ext import ChatMemberHandler
import logging

async def logger(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logging.info("Received /start command: %s", context)
    logging.info("Bot details: %s", context.bot)
    logging.info("arguments: %s", context.args)
    logging.info("user_data: %s", context.chat_data)
    logging.info("Update details: %s", update)

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Update → Represents an incoming update from Telegram, like a message or command.
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    
    # This sends a message back to the user who typed /start. The chat_id parameter tells the bot where to send the message. In Telegram, every chat has a unique ID: A private chat with a user has an ID. A group or channel has an ID.
    await context.bot.send_message(chat_id=update.effective_chat.id, text="Hello! I'm your Josh's bot.")

async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    await update.message.reply_text("Welcome to Josh's help message.")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    await context.bot.send_message(chat_id=update.effective_chat.id, text=update.message.text)

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)

    # new_chat_members → List of new members that were added to the chat.
    new_member = update.message.new_chat_members
    for member in new_member:
        await update.message.reply_text(f"Welcome to the group, {member.full_name}!")   
    print("New members:", new_member)
    
if __name__ == '__main__': 
    logging.info("Bot is starting...")

    # ApplicationBuilder → Used to create your bot app. Think of it as starting a new bot instance.
    app = ApplicationBuilder().token("7082864422:AAGqRNfu-sXqT3ypBKQC4wrvND-YfISxTBw").build() # .build() → Finalizes and creates the bot instance.

    # CommandHandler → Lets your bot listen for commands like /start, /help, etc.
    start_handler = CommandHandler(command='start', callback=start) # This tells the bot: “Whenever someone types /start, run the start function.”
    help_handler = CommandHandler(command='help', callback=help)
    welcome_handler = MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome)
    
    # In Telegram, commands are messages that start with '/', like /start, /help, /echo. ~filters.COMMAND → Exclude commands (like /start or /help) from triggering this handler.
    echo_handler = MessageHandler(filters.TEXT & ~filters.COMMAND, echo) # filters.TEXT → Only handle text messages.

    # Adds the start_handler to the bot so it actually listens for /start.
    app.add_handler(start_handler)
    app.add_handler(help_handler)
    app.add_handler(echo_handler)
    app.add_handler(welcome_handler)

    # “Polling” → The bot checks Telegram constantly for new messages or commands.
    app.run_polling()