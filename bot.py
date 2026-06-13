import os
from telegram.ext import Application, CommandHandler, CallbackQueryHandler
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

async def start(update, context):
    keyboard = [
        [InlineKeyboardButton("1.Robb Stark", callback_data="Robb Stark")],
        [InlineKeyboardButton("2.Joffrey Baratheon", callback_data="Joffrey Baratheon")],
        [InlineKeyboardButton("3.Stannis Baratheon", callback_data="Stannis Baratheon")],
        [InlineKeyboardButton("4.Daenerys Targaryen", callback_data="daeneys Targaryan")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("welcome my lord.\nwho's your king?", reply_markup=reply_markup)

async def button(update, context):
    query = update.callback_query
    await query.answer()
    if query.data == "Robb Stark":
        await query.edit_message_text("king in the north.")
    elif query.data == "Joffrey Baratheon":
        await query.edit_message_text("Jaime lannister's bastard.")
    elif query.data == "Stannis Baratheon":
        await query.edit_message_text("robert's brother")
    elif query.data == "daeneys Targaryan":
        await query.edit_message_text("Mother of DRAGONS.")

token = os.environ.get("TOKEN")
app = Application.builder().token(token).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.run_polling()
