from .game.quiz import start_quiz
from .game.review import show_wrong_questions, start_review
from .game.statistics import create_statistics, show_statistics


def choose_mode():
    print("\\n========== 選擇出題模式 ==========")
    print("1. 中文 → 英文")
    print("2. 英文 → 中文")
    print("3. 元素符號 → 中文")
    print("4. 原子序 → 元素符號")
    print("5. 隨機混合")
    print("0. 返回主選單")
    while True:
        choice = input("請選擇：").strip()
        if choice in {"0", "1", "2", "3", "4", "5"}:
            return choice
        print("輸入無效，請重新選擇。")

def main():
    wrong_questions = []
    last_stats = create_statistics()

    while True:
        print("\\n" + "=" * 38)
        print(f"{'ElementQuiz':^38}")
        print(f"{'元素週期表複習遊戲':^38}")
        print("=" * 38)
        print("1. 開始遊戲")
        print("2. 錯題複習")
        print("3. 查看本次成績")
        print("4. 查看錯題")
        print("5. 離開遊戲")

        choice = input("請選擇功能：").strip()

        if choice == "1":
            mode = choose_mode()
            if mode != "0":
                last_stats = start_quiz(mode, wrong_questions)
        elif choice == "2":
            start_review(wrong_questions)
        elif choice == "3":
            show_statistics(last_stats, "最近一輪成績")
        elif choice == "4":
            show_wrong_questions(wrong_questions)
        elif choice == "5":
            print("\\n感謝使用 ElementQuiz！")
            break
        else:
            print("輸入無效，請輸入 1～5。")

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\\n\\n遊戲已結束。")
