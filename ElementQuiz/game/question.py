import random
from ..elements import ELEMENTS

MODES = {
    "1": ("中文 → 英文", "zh", "en", "請輸入英文名稱"),
    "2": ("英文 → 中文", "en", "zh", "請輸入中文名稱"),
    "3": ("符號 → 中文", "symbol", "zh", "請輸入中文名稱"),
    "4": ("原子序 → 符號", "number", "symbol", "請輸入元素符號"),
}

def get_random_element(elements=ELEMENTS):
    return random.choice(elements)

def get_question_mode(selected_mode):
    if selected_mode == "5":
        return random.choice(list(MODES.values()))
    return MODES[selected_mode]

def generate_question(selected_mode, elements=ELEMENTS):
    element = get_random_element(elements)
    mode_name, question_key, answer_key, prompt = get_question_mode(selected_mode)
    return {
        "element": element,
        "mode_name": mode_name,
        "question": element[question_key],
        "answer": str(element[answer_key]),
        "prompt": prompt,
    }
