# Telegram Weather Bot

A simple Python Telegram bot that provides current weather and a three-day forecast using WeatherAPI.

## Features

- Search for weather by city name.
- Select from 21 cities in Kazakhstan using an interactive keyboard.
- View temperature, humidity, wind speed and weather conditions.
- View a forecast of up to three days, depending on the API plan.
- Handle invalid city names and API errors.

## Technologies

Python, pyTelegramBotAPI, Requests, WeatherAPI and python-dotenv.

## Installation and setup

Install Python 3.10 or newer. Open a terminal in the project folder.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1` and copy the example with `Copy-Item .env.example .env` instead.

Get a Telegram bot token from [BotFather](https://t.me/BotFather) and an API key from [WeatherAPI](https://www.weatherapi.com/). Open `.env` and replace the placeholders with your own keys. Never commit `.env` to GitHub.

## Run the bot

```bash
python bot.py
```

Open your bot in Telegram and send `/start`, `/choose_city` or a city name. Stop the bot with Ctrl+C. It must remain running to answer messages. Do not run multiple polling applications with the same bot token simultaneously.

## Project structure

- `bot.py` — bot commands and weather API integration.
- `requirements.txt` — Python dependencies.
- `.env.example` — configuration template.
- `.gitignore` — files excluded from version control.
