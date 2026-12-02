import os
from telegram import Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters
from inicio import inicio, botones, teclado_menu, recibir_cantidad, miid

TOKEN = os.environ.get("TOKEN")

async def comando_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await inicio(update, context)

async def ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌑 AYUDA ECLIPSE 🌑\n\n"
        "/start - Despertar en el Eclipse\n"
        "/tienda - Changarro de Doña Lupe\n"
        "/fragmentos - Museo del Universo\n"
        "/recompensa - Ganar monedas\n"
        "/banco - Ver tu banco\n"
        "/mi_eclipse - Ver tu coleccion\n"
        "/miid - Ver tu ID para regalos\n\n"
        "Todo tambien lo puedes hacer con los botones ✨",
        reply_markup=teclado_menu()
    )

tienda = comando_menu
fragmentos = comando_menu
recompensa = comando_menu
banco = comando_menu
eclipse = comando_menu

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", inicio))
app.add_handler(CommandHandler("inicio", inicio))
app.add_handler(CommandHandler("ayuda", ayuda))
app.add_handler(CommandHandler("tienda", tienda))
app.add_handler(CommandHandler("fragmentos", fragmentos))
app.add_handler(CommandHandler("recompensa", recompensa))
app.add_handler(CommandHandler("banco", banco))
app.add_handler(CommandHandler("mi_eclipse", eclipse))
app.add_handler(CommandHandler("miid", miid))
app.add_handler(CallbackQueryHandler(botones))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_cantidad))

print("🌑 Bot ECLIPSE encendido... Changarro de Doña Lupe abierto 🩸")
app.run_polling()   
