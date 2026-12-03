# ===== bot.py - ECLIPSE - COMPLETO Y ARREGLADO =====
import os
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters
from inicio import inicio, miid, botones, recibir_cantidad
from banco import banco, banco_callbacks

TOKEN = os.environ.get("TOKEN") or "9035774135:AAG4cegebKRiZscSaa1obLj0YfRHXiOxePo"

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", inicio))
    app.add_handler(CommandHandler("banco", banco))
    app.add_handler(CommandHandler("miid", miid))

    # IMPORTANTE: primero el del banco nuevo (reg_), luego el general
    app.add_handler(CallbackQueryHandler(banco_callbacks, pattern="^(reg_|cerrar_banco)"))
    app.add_handler(CallbackQueryHandler(botones))

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_cantidad))

    print("🌑 Bot ECLIPSE encendido... Changarro de Doña Lupe abierto 🩸")
    app.run_polling()

if __name__ == "__main__":
    main()