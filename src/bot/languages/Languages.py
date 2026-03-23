from engine.languages.Languages import Languages
from bot.app.AppConfig import APP_CONFIG
from bot.languages.en import EN_LOCALE

languages = Languages(active_lang=APP_CONFIG.default_language)