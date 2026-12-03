import questions

def check_answer(a, b):
    return a == b

game_running = True
while game_running:
    right_answer = 0
    for question in questions.all_questions:
        while True:
            user_answer = input(f"{question['question']}Твой ответ: ")
            try:
                user_answer = int(user_answer)
            except ValueError:
                print("Пожалуйста, введи число от 1 до 4.")
                continue
            if user_answer < 1 or user_answer > 4:
                print("Пожалуйста, введи число от 1 до 4.")
                continue
            else:
                break
        if check_answer(question["correct_answer"], user_answer):
            right_answer += 1
            print("Верно!")
            print(question['fact'])
            print()
        else:
            print("Неверно.")
            print(f"Правильный ответ: {question['correct_answer']}")
            print(question['fact'])
            print()


    percent_questions = 100/len(questions.all_questions) * right_answer
    print(f"Правильных ответов: {right_answer}/{len(questions.all_questions)} ({int(percent_questions)}%)")

    if percent_questions == 100:
        print("Все ответы правильные!")
    elif percent_questions >= 60:
        print("Хорошая работа!")
    else:
        print("Продолжайте практиковаться!")

    while True:
        game_again = input("Хочешь сыграть ещё раз? (да/нет): ").lower()
        if game_again == "да":
            break
        elif game_again == "нет":
            print("Спасибо за игру!")
            game_running = False
            break