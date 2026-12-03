
import streamlit as st
import questions

st.set_page_config(
    page_title="Викторина",
    page_icon="🎯"
)

st.title("🎯 Географическая викторина")
st.write("Проверь свои знания географии!")

if "question_index" not in st.session_state:
    st.session_state.question_index = 0
    st.session_state.right_answer = 0
    st.session_state.answered = False

all_questions = questions.all_questions
total_questions = len(all_questions)

if st.session_state.question_index < total_questions:

    question = all_questions[st.session_state.question_index]

    st.progress(
        st.session_state.question_index / total_questions
    )

    st.subheader(
        f"Вопрос {st.session_state.question_index + 1} из {total_questions}"
    )

    st.write(question["question"])

    if not st.session_state.answered:

        with st.form("answer_form"):
            user_answer = st.radio(
                "Выбери номер ответа:",
                [1, 2, 3, 4]
            )

            submitted = st.form_submit_button("Ответить")

        if submitted:
            st.session_state.answered = True

            if user_answer == question["correct_answer"]:
                st.session_state.right_answer += 1
                st.session_state.is_correct = True
            else:
                st.session_state.is_correct = False

            st.rerun()

    else:
        if st.session_state.is_correct:
            st.success("Правильно! Молодец!")
        else:
            st.error(
                f"Неверно! Правильный ответ: {question['correct_answer']}"
            )

        st.info(question["fact"])

        if st.button("Следующий вопрос"):
            st.session_state.question_index += 1
            st.session_state.answered = False
            st.rerun()

else:
    score = st.session_state.right_answer
    percentage = int(score / total_questions * 100)

    st.title("Викторина завершена!")
    st.metric("Твой результат", f"{score}/{total_questions}")
    st.metric("Правильных ответов", f"{percentage}%")

    if percentage == 100:
        st.success("Отлично! Все ответы правильные!")
    elif percentage >= 60:
        st.success("Хорошая работа!")
    else:
        st.info("Продолжай практиковаться!")

    if st.button("Пройти ещё раз"):
        st.session_state.question_index = 0
        st.session_state.right_answer = 0
        st.session_state.answered = False
        st.rerun()
