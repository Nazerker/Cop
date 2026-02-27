# Cop
Сорчик
import telebot
from telebot import types

TOKEN = "8278334192:AAFcw7AF4luwmLHxjk1S_t2"
bot = telebot.TeleBot(TOKEN)


def load_questions(filename):
    with open(filename, 'r', encoding="utf-8") as file:
        questions = json.load(file)
    return questions

questions = load_questions("questions.json")

import json
data = {
    "question":"Who is the best superhero?",
    "answer1": "Shazam",
    "answer2": "Superman",
    "answer3": "Wonder Woman",
    "answer4": "Batman",
    "right_answer": "Shazam"
},
{
    "question":"The coolest magic user?",
    "answer1": "Zatanna",
    "answer2": "DR Fate",
    "answer3":"Shazam",
    "answer4":"Constantine",
    "right_answer": "Shazam"
},
{
    "question": "The best child hero?",
    "answer1": "Robin",
    "answer2": "Superboy",
    "answer3": "Shazam",
    "answer4": "Flatline",
    "right_answet": "Shazam"
}

with open('data.json', 'w') as f:
    json.dump(data, f)

user_question_index = () #chat_id -> questionm index
user_score = ()          #chat_id -> points


def send_question(chat_id):
    index = user_question_index.get(chat_id, 0)

    if index >= len(questions):
        score = user_score.get(chat_id,0)
        bot.send_message(
            chat_id,
            f" VICTORINE OVER!!!\n"
            f"YOUR RESULT: {score} out pof {len(questions)}"
        )
        return
    
    q = questions[index]

    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for i in range(1, 5):
        keyboard.add(types.KeyboardButton(q[i]))

    keyboard.add(types.KeyboardButton("-> NEXT QUESTIONNN"))

    bot.send_message(chat_id,f"??? {q[0]}", reply_markup=keyboard)


@bot.message_handler(commands=["start"])
def strat(message):
    chat_id = message.chat.id
    user_question_index[chat_id] = 0
    user_score[chat_id] = 0
    send_question(chat_id)


@bot.message_handler(func=Lambda message:True)
def handle_answer(message):
    chat_id = message.chat.id

    if chat_id not in user_question_index:
        return
    
    index = user_question_index[chat_id]

    if message.text == "-> NEXT QUESTION":
        user_question_index[chat_id] += 1
        send_question(chat_id)
        return
    
    if index >= len(questions):
        return
    
    correct_answer = questions[index][5]

    if message.text == correct.answer:
        user_score[chat_id] += 1
        bot.send_message(chat_id, "CORRECT!!!")
    else:
        bot.send_message(
            chat_id,
            f"INCORRECT!!! CORRECT ANSWER: {correct_answer}"
        )


bot.polling()
