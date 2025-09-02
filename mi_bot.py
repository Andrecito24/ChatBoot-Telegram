import random
import requests
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from telegram.ext import CallbackContext

# Función para crear el teclado con botones
def create_main_keyboard():
    return ReplyKeyboardMarkup([
        [KeyboardButton('Ver el clima 🌦️')],
        [KeyboardButton('Cita aleatoria 📜')],
        [KeyboardButton('Contar un chiste 😂')],
        [KeyboardButton('Noticias 📰')],
        [KeyboardButton('Música aleatoria 🎶')],
        [KeyboardButton('Volver al menú principal 🏠')]
    ], one_time_keyboard=True, resize_keyboard=True)

# Comando /start: menú principal
async def start(update: Update, context: CallbackContext):
    user_name = update.message.from_user.first_name
    welcome_message = f"¡Hola, {user_name}! 👋 Soy tu bot. ¿Qué te gustaría hacer?"
    
    # Mostrar el menú principal
    reply_markup = create_main_keyboard()
    await update.message.reply_text(welcome_message, reply_markup=reply_markup)

# Comando /help
async def help_command(update: Update, context: CallbackContext):
    help_text = (
        "Este bot te puede ayudar con varias funciones interesantes. Aquí tienes lo que puedes hacer:\n\n"
        "/start - Inicia una conversación con el bot.\n"
        "/help - Muestra esta ayuda.\n"
        "¡O puedes hacer clic en los botones de abajo para interactuar conmigo! 😄"
    )
    await update.message.reply_text(help_text)

# Cita aleatoria
async def quote(update: Update, context: CallbackContext):
    quotes = [
        "La vida es lo que pasa mientras estás ocupado haciendo otros planes. – John Lennon",
        "El éxito es la suma de pequeños esfuerzos repetidos día tras día. – Robert Collier",
        "No busques el momento perfecto, solo hazlo. – Anónimo",
        "Todo lo que puedes imaginar es real. – Pablo Picasso",
        "El futuro pertenece a quienes creen en la belleza de sus sueños. – Eleanor Roosevelt"
    ]
    random_quote = random.choice(quotes)
    reply_markup = create_main_keyboard()
    await update.message.reply_text(f"📜 *Cita aleatoria*\n\n{random_quote}", parse_mode="Markdown", reply_markup=reply_markup)

# Contar chistes
async def joke(update: Update, context: CallbackContext):
    jokes = [
        "¿Por qué el libro de matemáticas estaba triste? Porque tenía demasiados problemas.",
        "¿Cuál es el colmo de un electricista? No encontrar su corriente de trabajo.",
        "¿Por qué los pájaros no usan Facebook? Porque ya tienen Twitter.",
        "¿Cómo maldice un pollito a otro pollito? ¡Cal...dito seas!",
        "Un hombre va al doctor y le dice: ‘¡Doctor, me duele todo el cuerpo!’. El doctor responde: ‘¿Cómo es eso posible?’. El hombre contesta: ‘¡Me toco y me duele! Me toco la cabeza, y me duele; me toco el brazo, y me duele; me toco la pierna, y me duele!’. El doctor lo mira y le dice: ‘Lo que pasa es que tiene el dedo roto’."
    ]
    random_joke = random.choice(jokes)
    reply_markup = create_main_keyboard()
    await update.message.reply_text(f"😂 *Chiste*\n\n{random_joke}", reply_markup=reply_markup)

# Obtener noticias
async def news(update: Update, context: CallbackContext):
    news_api_key = 'YOUR_NEWS_API_KEY'  # Regístrate en https://newsapi.org/ para obtener tu clave de API
    url = f'https://newsapi.org/v2/top-headlines?country=us&apiKey={news_api_key}'
    
    response = requests.get(url)
    news_data = response.json()
    
    if news_data['status'] == 'ok' and news_data['articles']:
        top_article = news_data['articles'][0]
        title = top_article['title']
        description = top_article['description']
        url = top_article['url']
        
        reply_markup = create_main_keyboard()
        await update.message.reply_text(f"📰 *Última noticia*\n\n*{title}*\n{description}\n\nLeer más: {url}", reply_markup=reply_markup)
    else:
        await update.message.reply_text("Lo siento, no pude obtener las noticias en este momento.", reply_markup=create_main_keyboard())

# Enviar música aleatoria
async def music(update: Update, context: CallbackContext):
    songs = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",  # Rickroll :D
        "https://www.youtube.com/watch?v=Kq8i5HtbhO0",  # Another example
        "https://open.spotify.com/track/1A9yKBRpvjo6IjxFz56Fdy",  # Example from Spotify
    ]
    random_song = random.choice(songs)
    reply_markup = create_main_keyboard()
    await update.message.reply_text(f"🎶 *Música aleatoria*\n\nEscucha esta canción: {random_song}", reply_markup=reply_markup)

# Ver el clima (ejemplo)
async def weather(update: Update, context: CallbackContext):
    city = ' '.join(context.args) if context.args else "Buenos Aires"
    weather_message = f"🔍 Buscando el clima para: *{city}*...\n\n"
    weather_message += "🌤️ El clima es soleado con una temperatura de 25°C (esto es solo un ejemplo)."
    
    reply_markup = create_main_keyboard()
    await update.message.reply_text(weather_message, parse_mode='Markdown', reply_markup=reply_markup)

# Comando para volver al menú principal
async def go_home(update: Update, context: CallbackContext):
    await start(update, context)

# Configuración del bot y manejo de comandos
def main():
    # Reemplaza 'YOUR_TOKEN' con tu token de BotFather
    application = Application.builder().token("8327152342:AAFAeRxCxEO0nFRtUdqd_dEVtfouz8b3P6M").build()

    # Comandos disponibles
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("quote", quote))  # Comando para cita aleatoria
    application.add_handler(CommandHandler("joke", joke))    # Comando para contar chistes
    application.add_handler(CommandHandler("news", news))    # Comando para mostrar noticias
    application.add_handler(CommandHandler("music", music))  # Comando para música aleatoria
    application.add_handler(CommandHandler("weather", weather))  # Comando para clima
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, go_home))  # Para manejar clics en los botones
    
    # Ejecutar el bot
    application.run_polling()

if __name__ == '__main__':
    main()