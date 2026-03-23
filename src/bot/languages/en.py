# ? bot engine
from engine.languages.Locale import Locale


# ? constats
from bot.config.BotCommands import BOT_COMMANDS, BOT_MESSAGES
from bot.config.BotButtons import BOT_BUTTONS

from bot.data.links import CODELEVELS_LINKS


EN_LOCALE = Locale(
    language_name="en",
    command_descriptions={
        BOT_COMMANDS.start: "Start",
    },
    button_texts={
        BOT_BUTTONS.languages: ["English", "Русский"],
    },
    messages={
        BOT_MESSAGES.start_token: [
            f"👋 Hey, what's up!",
            f"I'm a CodeLevels bot. Nice to meet you!",
            f"Please copy your telegram connection token from your [account]({CODELEVELS_LINKS.account}) and send it to me:",
        ],
        BOT_MESSAGES.start_token_success: [
            f"✅ Token successfully connected!",
            "Now I know you, {first_name}!",  
            f"You can use all the features of the bot, including progress tracking. Use left menu to navigate through sections.",
        ],
        BOT_MESSAGES.start_token_error: [
            f"❌ Failed to connect token!",
            f"Please double-check the token in your [account]({CODELEVELS_LINKS.account})",
        ],
        BOT_MESSAGES.start_already_authenticated: [
            "👋 Hey, {first_name}!",
            "What's on your mind today?",
        ],
    },
)
