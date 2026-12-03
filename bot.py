# ===== bot.py - ECLIPSE - COMPLETO Y ARREGLADO =====
import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters
from inicio import inicio, miid, botones, recibir_cantidad
from banco import banco, banco_callbacks

TOKEN = os.environ.get("TOKEN")

# Esto es solo para que Render vea un puerto abierto
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot Eclipse esta vivo!")
    def log_message(self, *args):
        pass

def mantener_vivo():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

def main():
    threading.Thread(target=mantener_vivo, daemon=True).start()
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", inicio))
    app.add_handler(CommandHandler("banco", banco))
    app.add_handler(CommandHandler("miid", miid))

    # IMPORTANTE: primero el del banco nuevo (reg_), luego el general
    app.add_handler(CallbackQueryHandler(banco_callbacks, pattern="^(reg_|cerrar_banco)"))
    app.add_handler(CallbackQueryHandler(botones))

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_cantidad))

    print("Bot ECLIPSE encendido... Changarro de Dona Lupe abierto")
    app.run_polling()

if __name__ == "__main__":
    main()
