from .elements import ELEMENTS
from .game.quiz import start_quiz
from .game.review import show_wrong_questions, start_review
from .game.statistics import show_statistics, create_statistics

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

def choose_range():
    print("\\n========== 選擇元素範圍 ==========")
    print("1. 全部元素（1～118）")
    print("2. 前 20 個元素（1～20）")
    print("3. 依原子序自訂範圍")
    print("0. 返回主選單")

    while True:
        choice = input("請選擇範圍：").strip()
        if choice == "0":
            return None
        if choice == "1":
            return ELEMENTS
        if choice == "2":
            return [element for element in ELEMENTS if element["number"] <= 20]
        if choice == "3":
            start = read_atomic_number("起始原子序（1～118）：")
            end = read_atomic_number("結束原子序（1～118）：")
            if start > end:
                start, end = end, start
            selected = [
                element for element in ELEMENTS
                if start <= element["number"] <= end
            ]
            print(f"已選擇原子序 {start}～{end}，共 {len(selected)} 個元素。")
            return selected
        print("輸入無效，請重新選擇。")

def read_atomic_number(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and 1 <= int(value) <= 118:
            return int(value)
        print("請輸入 1～118 之間的整數。")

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
            elements = choose_range()
            if elements is None:
                continue
            mode = choose_mode()
            if mode != "0":
                print(f"\\n本輪範圍：原子序 {elements[0]['number']}～{elements[-1]['number']}")
                last_stats = start_quiz(mode, wrong_questions, elements)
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
