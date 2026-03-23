from engine.bot.Bot import Bot
from bot.app.AppConfig import APP_CONFIG
from bot.api.DjangoAPI import django_api

bot = Bot(app_config=APP_CONFIG, api_client=django_api)