def transform_numbers(a, b, c):
    def transform(x):
        return x**2 if x > 0 else x
    return transform(a), transform(b), transform(c)

def compare_modules(a, b, c):
    nums = [a, b, c]
    abs_vals = [abs(a), abs(b), abs(c)]
    result = ""
    if abs_vals[0] == abs_vals[1]:
        result += f"|{nums[0]}| = |{nums[1]}| "
    if abs_vals[1] == abs_vals[2]:
        result += f"|{nums[1]}| = |{nums[2]}| "
    if abs_vals[0] == abs_vals[2]:
        result += f"|{nums[0]}| = |{nums[2]}| "
    sorted_abs = sorted(abs_vals)
    if len(set(abs_vals)) > 1:
        result += f"<|{sorted_abs[-1]}|"
    return result.strip()

def translate(key, lang):
    data = {
        "uk": {
            "language": "Мова: Українська",
            "numbers": "Три числа a, b, c:",
            "task": "Додатні возвести в квадрат, а від’ємні залишити без змін, порівняти модулі отриманих чисел."
        },
        "en": {
            "language": "Language: English",
            "numbers": "Three numbers a, b, c:",
            "task": "Square positive numbers, leave negative unchanged, compare absolute values."
        }
    }
    if lang not in data:
        lang = "uk"
    return data[lang][key]

def save_data(a, b, c, lang):
    with open("MyData.txt", "w", encoding="utf-8") as f:
        f.write(f"{a} {b} {c}\n")
        f.write(lang)

def read_data():
    try:
        with open("MyData.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
            nums = list(map(int, lines[0].split()))
            lang = lines[1].strip()
            return nums, lang
    except:
        return None, None