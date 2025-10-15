import telebot
import openai

# 🔑 ВСТАВЬ СВОИ ДАННЫЕ НИЖЕ
TELEGRAM_TOKEN = "ВСТАВЬ_ТУТ_ТОКЕН_СВОЕГО_БОТА_ИЗ_BOTFATHER"
OPENAI_API_KEY = "ВСТАВЬ_ТУТ_СВОЙ_API_КЛЮЧ"

# инициализация клиентов
bot = telebot.TeleBot(TELEGRAM_TOKEN)
openai.api_key = OPENAI_API_KEY

# функция для расшифровки голосовых сообщений
@bot.message_handler(content_types=['voice'])
def transcribe_and_translate(message):
    try:
        # скачиваем аудиофайл
        file_info = bot.get_file(message.voice.file_id)
        file = bot.download_file(file_info.file_path)
        with open("voice.ogg", "wb") as f:
            f.write(file)

        # отправляем на расшифровку в OpenAI Whisper
        with open("voice.ogg", "rb") as audio:
            transcript = openai.audio.transcriptions.create(
                model="gpt-4o-mini-transcribe",
                file=audio
            )

        text = transcript.text

        # переводим на русский
        translation = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Переведи следующий текст с иврита на русский:"},
                {"role": "user", "content": text}
            ]
        )

        translated_text = translation.choices[0].message.content
        bot.reply_to(message, f"🗣 Расшифровка:\n{text}\n\n🇷🇺 Перевод:\n{translated_text}")

    except Exception as
