def calculate_accuracy(correct, total):
    if total == 0:
        return 0.0
    return correct / total * 100

def update_score(stats, is_correct):
    stats["total"] += 1
    if is_correct:
        stats["correct"] += 1
        stats["streak"] += 1
        stats["best_streak"] = max(stats["best_streak"], stats["streak"])
    else:
        stats["wrong"] += 1
        stats["streak"] = 0

def show_statistics(stats, title="目前成績"):
    accuracy = calculate_accuracy(stats["correct"], stats["total"])
    print("\\n" + "=" * 38)
    print(f"{title:^38}")
    print("=" * 38)
    print(f"答題數：{stats['total']}")
    print(f"答對：{stats['correct']}　答錯：{stats['wrong']}")
    print(f"正確率：{accuracy:.1f}%")
    print(f"目前連續答對：{stats['streak']}")
    print(f"最高連續答對：{stats['best_streak']}")
    print("=" * 38)

def create_statistics():
    return {"total": 0, "correct": 0, "wrong": 0, "streak": 0, "best_streak": 0}
