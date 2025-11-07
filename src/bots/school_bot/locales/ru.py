# ? bot engine
from bot_engine.languages.Locale import Locale, MessagePrefix

# ? constats
from bots.school_bot.config.BotCommands import (
    ADMIN_COMMANDS,
    GUEST_COMMANDS,
    USER_COMMANDS,
)
from bots.school_bot.config.BotButtons import BOT_BUTTONS

from bot_engine.data.Links import (
    TELEGRAM_LINKS,
    YOUTUBE_LINKS,
    WEBSITE_DOMAIN,
)


RU_LOCALE = Locale(
    language_name="ru",
    command_descriptions={
        USER_COMMANDS.start: "Старт",
        USER_COMMANDS.schedule: "Расписание",
        USER_COMMANDS.homework: "Домашка",
        USER_COMMANDS.payment: "Оплата",
        USER_COMMANDS.version: "Что нового в боте?",
    },
    button_texts={
        BOT_BUTTONS.languages: ["Русский", "Українська"],
        BOT_BUTTONS.days_of_the_week: [
            "Понедельник",
            "Вторник",
            "Среда",
            "Четверг",
            "Пятница",
            "Суббота",
            "Воскресенье",
        ],
    },
    messages={
        GUEST_COMMANDS.start: [
            "Привет, {}!",
            f"Этот бот - приватный. Он доступен только студентам платформы EXPAND."
            f"Ты можешь посмотреть мой [ютуб]({YOUTUBE_LINKS.channel}), [сайт]({WEBSITE_DOMAIN}) или написать мне [лично]({TELEGRAM_LINKS.best_prepod}), чтобы записаться к нам на обучение",
        ],
        
        USER_COMMANDS.start: [
            "Привет, {}! \n\nЧудный день, не так ли?",
            f"/{USER_COMMANDS.schedule} Когда мой урок?\n/{USER_COMMANDS.homework} Домашка\n/{USER_COMMANDS.payment} Оплата\n/{USER_COMMANDS.version} Что нового в боте?",
        ],
        USER_COMMANDS.schedule: [
            "Ссылка на Zoom:\nhttps://us04web.zoom.us/j/5302871397?pwd=b1hVdmRKWXpvc3Vkblo5WkxmamVCdz09",
        ],
        USER_COMMANDS.schedule + "_link": [
            "Ссылка на Zoom:\nhttps://us04web.zoom.us/j/5302871397?pwd=b1hVdmRKWXpvc3Vkblo5WkxmamVCdz09"
        ],
        USER_COMMANDS.payment: [
            "Цена в этом месяце: _{} грн_",
            "*{}* уроки в этом месяце",
            "Показать реквизиты: /card",
        ],

        USER_COMMANDS.card: [
            "Приватбанк, Лукьяненко Д.",
            "`5457 0825 1987 4544`",
            "Монобанк, Лукьяненко О.",
            "`4441 1110 0790 1022`",
        ],
        
        USER_COMMANDS.version: ["Что нового в боте 👓"],
        USER_COMMANDS.homework: [
            "Домашнее задание:",
            "https://www.notion.so/expnd/1ed3a4b40c6380c0bb39f9d1510fe72f",
        ],

        
        #? /ps
        ADMIN_COMMANDS.ps: ["Получил денежек: *{} грн*", "В пути: *{} грн*"],
        
        #? /us
        ADMIN_COMMANDS.us: ["▶ Какой день меняем?"],
        ADMIN_COMMANDS.us + "_new_schedule": ["✍ Впиши новое расписание"],
        ADMIN_COMMANDS.us + MessagePrefix.failed: ["❌ Не удалось обновить расписание"],
        ADMIN_COMMANDS.us + MessagePrefix.success: ["⏰ Новое расписание прибыло! Смотри /schedule"],
        
        #? /cs
        ADMIN_COMMANDS.cs: ["▶ Какой день хочешь очистить?"],
        ADMIN_COMMANDS.cs + MessagePrefix.failed: ["⚠ Расписание и так пустое или случилась ошибка /schedule"],
        ADMIN_COMMANDS.cs + MessagePrefix.success: ["🧹 Расписание на выбранный день очищено! Смотри /schedule"],
        
        #? /uu
        ADMIN_COMMANDS.uu + MessagePrefix.sequence_start: ["▶ Выбери пользователя"],
        ADMIN_COMMANDS.uu + "_select_key": ["🦆 Что меняем?"],
        ADMIN_COMMANDS.uu + MessagePrefix.type_new_value: ["✍ Новое значение"],
        ADMIN_COMMANDS.uu + MessagePrefix.failed: ["❌ Не удалось обновить пользователя"],
        ADMIN_COMMANDS.uu + MessagePrefix.success: ["✅ Пользователь обновлён! Смотри /payment"],
        
        #? payment
        ADMIN_COMMANDS.payment + MessagePrefix.sequence_start: ["Статус оплаты"],
        ADMIN_COMMANDS.payment + MessagePrefix.failed: ["❌ Не удалось обновить оплату"],
        ADMIN_COMMANDS.payment + MessagePrefix.success: ["✅ Оплата изменилась! Смотри /payment"],
        
        
        
        # USER_COMMANDS.payment + "_amount": ["Цена в этом месяце: _{} грн_"],
        # USER_COMMANDS.payment + "_status": ["{} уроки в этом месяце"],
        # USER_COMMANDS.payment + "_see_cards": ["Показать реквизиты: /card"],
        # USER_COMMANDS.done: ["Спасибо, {}! Отчёт заполнен ☑"],
        # USER_COMMANDS.done + "_forbidden": [
        #     "Прости, {}, но ты уже заполнил(а) все необходимые отчёты за этот месяц 🙃",
        #     "До встречи на следующей неделе!",
        # ],
        # USER_COMMANDS.done + "_lessons_left": ["У тебя осталось ещё {} уроков в этом месяце 😎"],
        # USER_COMMANDS.done + "_no_lessons_left": [
        #     "В этом месяце у нас больше не намечается уроков 😎",
        #     "До встречи на следующей неделе!",
        # ],
        
        # ADMIN_COMMANDS.schedule_clear: [
        #     "График очищен, наполни его в /us или /edit_schedule"
        # ],
        # ADMIN_COMMANDS.db_clear: ["База пользователей очищена 🚮"],
        # ADMIN_COMMANDS.db_fill: ["Пользователи снова появились в базе данных 👍"],
        # ADMIN_COMMANDS.income + "_count": ["Студентов: *{}*"],
        # ADMIN_COMMANDS.income + "_dollar_amount": ["Возможный доход US: *${}*"],
        # ADMIN_COMMANDS.income + "_uah_amount": ["Возможный доход UAH: *{} грн*"],
        # ADMIN_COMMANDS.income + "_average": ["Средний доход со студента: *${}*"],
        # ADMIN_COMMANDS.version_add: ["{}, какой номер новой версии (только цифры) ❓"],
        # ADMIN_COMMANDS.version + "_latest": ["Последняя версия: {}"],
        # ADMIN_COMMANDS.version_add + "_prompt_changelog": ["Теперь кратко опиши изменения в новой версии (их увидят твои студенты)"],
        # ADMIN_COMMANDS.version_add + "_success": ["Новая версия бота опубликована в /version 😎"],
        # ADMIN_COMMANDS.update_user + "_select_user": ["Кого меняем?"],
        # ADMIN_COMMANDS.update_user + "_select_property": ["*Что* меняем?"],
        # ADMIN_COMMANDS.update_user + "_new_value_prompt": ["Какое значение задаём?"],
        # ADMIN_COMMANDS.update_user + "_success": ["⭐ Пользователь успешно изменён! Смотри /su"],
        # ADMIN_COMMANDS.see_user + "_intro": ["Кого смотрим?"],
        # ADMIN_COMMANDS.see_user + "_another_user": ["🥂 Жми /su для другого пользователя"],
        # ADMIN_COMMANDS.monthly_data_refresh + "_intro": ["Время обновить данные наших студентов..."],
        # ADMIN_COMMANDS.monthly_data_refresh + "_success": ["Данные студентов обновлены 👍\nСмотри /su"],
        # ADMIN_COMMANDS.weekly_replica + "_intro": ["Время создать реплику данных наших студентов..."],
        # ADMIN_COMMANDS.weekly_replica + "_success": ["Данные студентов реплицированы! ✅"],
        # ADMIN_COMMANDS.replica + "_success": ["🎄 Коллекция успешно реплицирована! 🎄"],
        # ADMIN_COMMANDS.replica + "_load_success": ["🎄 Данные успешно восстановлены из реплики! 🎄\nПроверь /su"],
        # ADMIN_COMMANDS.bulk_editor + "_select_user_type": ["Кого будем менять?"],
        # ADMIN_COMMANDS.bulk_editor + "_select_user_property": ["Что будем менять?"],
        # ADMIN_COMMANDS.bulk_editor + "_enter_new_value": ["Введи новое значение:"],
        # ADMIN_COMMANDS.bulk_editor + "_success": ["🏁 Пользователи успешно изменены!", "Смотри /su"],
        # ADMIN_COMMANDS.remove_user + "_select_user": ["Кого хочешь удалить?"],
        # ADMIN_COMMANDS.remove_user + "_success": ["Пользователь успешно удалён! Смотри /su"],
        # ADMIN_COMMANDS.payment_admin + "_users_list": ["Статус оплаты в этом месяце"],
        # ADMIN_COMMANDS.payment_admin + "_success_user_update": ["Оплата отмечена! Смотри /payment"],
        # ADMIN_COMMANDS.schedule_admin + "_days_list": ["Какой день меняем?"],
        # ADMIN_COMMANDS.schedule_admin + "_empty_schedule": ["На этот день ничего не запланировано! Впиши новое расписание"],
        # ADMIN_COMMANDS.schedule_admin + "_show_day_schedule": ["Расписание на этот день:"],
    },
)
