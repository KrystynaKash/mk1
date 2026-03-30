from functions import transform_numbers, compare_modules, translate, save_data, read_data
nums, lang = read_data()
if nums is None or len(nums) != 3:
    a, b, c = map(int, input("Введіть три числа a, b, c: ").split())
    lang = input("Введіть мову інтерфейсу: ")

    save_data(a, b, c, lang)
    print("Дані збережено в файл MyData.txt")

else:
    print(translate("language", lang))
    a, b, c = nums
    print(f"{translate('numbers', lang)} {a} {b} {c}")
    print(translate("task", lang))
    a1, b1, c1 = transform_numbers(a, b, c)
    print(a1, b1, c1)
    print(compare_modules(a1, b1, c1))