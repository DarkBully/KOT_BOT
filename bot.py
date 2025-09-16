from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
import config  # Здесь твой TELEGRAMM_BOT_TOKEN

# Данные учителей
teachers = {
    "teacher1": {
        "password": "1234",
        "schedule": {
            "2025-09-15": [
                {"course": "Python Base", "time": "09:00-11:00", "students": ["Serdar", "Yunus", "Alan"]},
                {"course": "MinexraftEdu", "time": "19-21:00", "students": ["Muhammetnur", "Altyn", "Aydana"]}
            ],
            "2025-09-16": [
                {"course": "MinecraftEdu", "time": "19:00-21:00", "students": ["Arslan", "Batyr"]},
                {"course": "MinecraftEdu", "time": "17:00-19:00", "students": ["Timur", "Oguljan"]}
            ]
        }
    },
    # "teacher2": {
    #     "password": "5678",
    #     "schedule": {
    #         "2025-09-15": [
    #             {"course": "Английский", "time": "09:00-10:30", "students": ["София", "Дмитрий"]}
    #         ]
    #     }
    # }
}

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["Учитель/Тютор"],
        ["Ученик"],
        ["Об учебном центре Sanly Sowat"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text("Привет! Выберите, кто вы:", reply_markup=reply_markup)

# Обработка сообщений
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    # 1️⃣ Выбор Учитель/Тютор
    if text == "Учитель/Тютор":
        await update.message.reply_text("Введите ваш секретный код, чтобы подтвердить личность:")
        context.user_data["awaiting_password"] = True
        return

    # 2️⃣ Проверка пароля 
    if context.user_data.get("awaiting_password"):
        for teacher_id, data in teachers.items():
            if text == data["password"]:
                context.user_data["teacher_id"] = teacher_id
                context.user_data["awaiting_password"] = False

                # Меню с датами расписания
                schedule_dates = list(data["schedule"].keys())
                keyboard = [[date] for date in schedule_dates] + [["Назад в главное меню"]]
                reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
                await update.message.reply_text("✅ Доступ подтверждён. Выберите дату:", reply_markup=reply_markup)
                return

        # Неверный пароль
        await update.message.reply_text("❌ Код неверный. Попробуйте снова.")
        return

    # 3️⃣ Работа с меню учителя
    teacher_id = context.user_data.get("teacher_id")
    if teacher_id:
        teacher = teachers[teacher_id]

        # Назад в главное меню
        if text == "Назад в главное меню":
            context.user_data.pop("teacher_id", None)
            await start(update, context)
            return

        # Если выбрана дата
        if text in teacher["schedule"]:
            context.user_data["selected_date"] = text
            courses = teacher["schedule"][text]
            # Показываем расписание и кнопки с курсами
            msg = f"📅 Расписание на {text}:\n\n"
            for course in courses:
                msg += f"{course['time']} — {course['course']}\n"
            keyboard = [[course["course"]] for course in courses] + [["Назад в меню"]]
            reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
            await update.message.reply_text(msg, reply_markup=reply_markup)
            return

        # Если выбрана кнопка курса
        selected_date = context.user_data.get("selected_date")
        if selected_date:
            for course in teacher["schedule"][selected_date]:
                if text == course["course"]:
                    students = ", ".join(course["students"])
                    await update.message.reply_text(f"👩‍🎓 Студенты на {course['course']}:\n{students}")
                    return

        # Кнопка назад в меню даты
        if text == "Назад в меню":
            schedule_dates = list(teacher["schedule"].keys())
            keyboard = [[date] for date in schedule_dates] + [["Назад в главное меню"]]
            reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
            await update.message.reply_text("Выберите дату:", reply_markup=reply_markup)
            return

def main():
    app = Application.builder().token(config.TELEGRAMM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Бот запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()
