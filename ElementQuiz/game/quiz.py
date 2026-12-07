from .question import generate_question
from .statistics import create_statistics, update_score, show_statistics
from .review import add_wrong_question

def normalize_answer(answer):
    return answer.strip().casefold()

def check_answer(user_answer, correct_answer):
    return normalize_answer(user_answer) == normalize_answer(correct_answer)

def start_quiz(selected_mode, wrong_questions, elements):
    stats = create_statistics()
    print("\\n開始答題！輸入 q 可以隨時結束本輪。")
    print("每 10 題會顯示一次統計。")

    while True:
        question = generate_question(selected_mode, elements)
        print("\\n" + "-" * 38)
        print(f"第 {stats['total'] + 1} 題｜{question['mode_name']}")
        print(f"題目：{question['question']}")
        user_answer = input(f"{question['prompt']}：").strip()

        if user_answer.lower() == "q":
            break

        is_correct = check_answer(user_answer, question["answer"])
        update_score(stats, is_correct)

        if is_correct:
            print("答對了！")
        else:
            print(f"答錯了！正確答案：{question['answer']}")
            add_wrong_question(wrong_questions, question, user_answer)

        print(f"目前分數：{stats['correct']} / {stats['total']}")
        if stats["total"] % 10 == 0:
            show_statistics(stats, "每 10 題統計")

    show_statistics(stats, "本輪最終成績")
    return stats
