import random

def add_wrong_question(wrong_questions, question, user_answer):
    wrong_questions.append({
        "element": question["element"],
        "mode_name": question["mode_name"],
        "question": question["question"],
        "answer": question["answer"],
        "user_answer": user_answer,
        "prompt": question["prompt"],
    })

def show_wrong_questions(wrong_questions):
    if not wrong_questions:
        print("\\n目前沒有錯題紀錄。")
        return
    print("\\n========== 本次錯題 ==========")
    for index, item in enumerate(wrong_questions, start=1):
        print(f"{index}. {item['mode_name']}｜題目：{item['question']}")
        print(f"   你的答案：{item['user_answer'] or '（未作答）'}")
        print(f"   正確答案：{item['answer']}")

def start_review(wrong_questions):
    if not wrong_questions:
        print("\\n目前沒有可以複習的錯題。")
        return
    questions = wrong_questions.copy()
    random.shuffle(questions)
    print("\\n========== 錯題複習 ==========")
    correct = 0
    for index, item in enumerate(questions, start=1):
        print(f"\\n第 {index}/{len(questions)} 題｜{item['mode_name']}")
        print(f"題目：{item['question']}")
        answer = input(f"{item['prompt']}（輸入 q 返回）：").strip()
        if answer.lower() == "q":
            break
        if answer.casefold() == item["answer"].casefold():
            print("正確！")
            correct += 1
        else:
            print(f"答錯，正確答案是：{item['answer']}")
    print(f"\\n本次複習答對：{correct} 題")
