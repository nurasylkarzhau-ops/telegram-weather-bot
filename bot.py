import os

import requests
import telebot
from dotenv import load_dotenv
from telebot import types

load_dotenv()

CITIES = [
    'Алматы', 'Астана', 'Шымкент', 'Актобе', 'Караганда', 'Тараз',
    'Усть-Каменогорск', 'Павлодар', 'Атырау', 'Семей', 'Кызылорда',
    'Костанай', 'Актау', 'Уральск', 'Петропавловск', 'Туркестан',
    'Темиртау', 'Талдыкорган', 'Экибастуз', 'Рудный', 'Кокшетау',
]


def get_weather(city, api_key):
    try:
        response = requests.get(
            'https://api.weatherapi.com/v1/forecast.json',
            params={'key': api_key, 'q': city, 'days': 3, 'aqi': 'no'},
            timeout=10,
        )
        data = response.json()
        if 'error' in data:
            if data['error'].get('code') == 1006:
                return 'City not found. Please try again.'
            return 'Weather service error. Please try again later.'
        response.raise_for_status()
        location, current = data['location'], data['current']
        report = [
            f"Current weather in {location['name']}, {location['country']}",
            f"Condition: {current['condition']['text']}",
            f"Temperature: {current['temp_c']} °C",
            f"Humidity: {current['humidity']}%",
            f"Wind speed: {current['wind_kph']} km/h",
            '\nForecast (up to 3 days):',
        ]
        for forecast in data['forecast']['forecastday']:
            day = forecast['day']
            report.append(
                f"\n{forecast['date']} — {day['condition']['text']}\n"
                f"Average temperature: {day['avgtemp_c']} °C\n"
                f"Max wind: {day['maxwind_kph']} km/h"
            )
        return '\n'.join(report)
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return 'Unable to retrieve weather. Please try again later.'


def main():
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    api_key = os.getenv('WEATHER_API_KEY')
    if not token or not api_key:
        raise SystemExit('Set TELEGRAM_BOT_TOKEN and WEATHER_API_KEY in .env first.')

    bot = telebot.TeleBot(token)

    @bot.message_handler(commands=['start', 'help'])
    def start(message):
        bot.reply_to(message, 'Привет! Напиши название города или используй /choose_city.')

    @bot.message_handler(commands=['choose_city'])
    def choose_city(message):
        keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        for i in range(0, len(CITIES), 3):
            keyboard.row(*CITIES[i:i + 3])
        bot.send_message(message.chat.id, 'Выберите город:', reply_markup=keyboard)

    @bot.message_handler(content_types=['text'])
    def weather(message):
        city = message.text.strip()
        if not city or city.startswith('/'):
            bot.reply_to(message, 'Введите название города или используйте /help.')
            return
        query = f'{city}, Kazakhstan' if city in CITIES else city
        bot.send_message(message.chat.id, get_weather(query, api_key),
                         reply_markup=types.ReplyKeyboardRemove())

    bot.infinity_polling()


if __name__ == '__main__':
    main()
