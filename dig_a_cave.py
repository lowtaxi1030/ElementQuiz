import random
import time
import os


def num_range(start, end, num):
    res = num
    if end is not None:
        res = min(res, end)
    if start is not None:  # 改成 if，確保下限也會被檢查
        res = max(res, start)
    return res


earth_input = input("請輸入總寬度(不要超過120): ")
EARTH_WIDTH = (
    int(earth_input) if earth_input.isdigit() and int(earth_input) <= 120 and earth_input
    else 30
)
EARTH_WIDTH = max(EARTH_WIDTH, 10)  # 確保最小寬度為10
user_width = input("請輸入你一開始想挖的寬度(不要超過20): ")
dig_caves = input("請輸入你想挖幾個洞(不要超過4): ")
dig_caves = (
    int(dig_caves) if dig_caves.isdigit() and int(dig_caves) <= 4 and dig_caves else 2
)
dig_start_x = [EARTH_WIDTH // 3 + i * (EARTH_WIDTH // 3) for i in range(dig_caves)]
dig_width = [
    int(user_width)
    if user_width.isdigit() and int(user_width) <= 20 and user_width
    else 5
] * dig_caves

map = []
MAP_HEIGHT = 20

line = "#" * EARTH_WIDTH
line = list(line)
for i in range(dig_caves):
    line[dig_start_x[i] : dig_start_x[i] + dig_width[i]] = " " * dig_width[i]
line = "".join(line)
print(line)
time.sleep(0.03)

while True:
    try:
        # 洞口移動
        for i in range(dig_caves):
            dig_start_x[i] += random.randint(-2, 2)  # 隨機移
        dig_start_x = [num_range(0, EARTH_WIDTH - dig_width[i], x) for i, x in enumerate(dig_start_x)]  # 確保不超出邊界

        # 挖洞寬度變化
        for i in range(dig_caves):
            dig_width[i] += random.randint(-1, 1)  # 隨機變化
        dig_width = [num_range(1, 20, w) for w in dig_width]  # 確保寬度在1到20之間

        # 顯示專區
        line = "#" * EARTH_WIDTH
        line = list(line)
        for i in range(dig_caves):
            line[dig_start_x[i] : dig_start_x[i] + dig_width[i]] = " " * dig_width[i]
        line = "".join(line)
        map.append(line)
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\n".join(map))
        if len(map) > MAP_HEIGHT:
            map.pop(0)
        time.sleep(0.03)

    except KeyboardInterrupt:
        print("\n挖洞結束！")
        print("要再挖一次嗎? (y/n): ", end="")
        choice = input().lower()
        if choice == "y":
            # 重置變數並重新開始
            dig_start_x = [EARTH_WIDTH // 3 + i * (EARTH_WIDTH // 3) for i in range(dig_caves)]
            dig_width = [5] * dig_caves
        else:
            print("再見！")
            break
        print("要重設數值嗎? (y/n): ", end="")
        choice = input().lower()
        if choice == "y":
            earth_input = input("請輸入總寬度(不要超過120): ")
            EARTH_WIDTH = (
                int(earth_input)
                if earth_input.isdigit() and int(earth_input) <= 120 and earth_input
                else 30
            )
            EARTH_WIDTH = max(EARTH_WIDTH, 10)  # 確保最小寬度為10
            user_width = input("請輸入你一開始想挖的寬度(不要超過20): ")
            dig_width = (
                int(user_width)
                if user_width.isdigit() and int(user_width) <= 20 and user_width
                else 5
            )
            dig_caves = input("請輸入你想挖幾個洞(不要超過4): ")
            dig_caves = (
                int(dig_caves) if dig_caves.isdigit() and int(dig_caves) <= 4 and dig_caves else 2
            )
            dig_start_x = [EARTH_WIDTH // 3 + i * (EARTH_WIDTH // 3) for i in range(dig_caves)]
            dig_width = [dig_width] * dig_caves
