#Лаборатая работа 2. Вариант 10

#Функция получает 3 типа данных:

#instr - пройдет ли инструктаж студентом?
#allowed - имеется ли допуск?
#commands - входной параметр функции: список команд, которые нужно выполнитьо порядку.
# Выход: список ответов по порядку команд.
# add/remove -> True (запись добавлена/удалена) или False
# status -> "Готов", "Нет инструктажа", "Нет допуска" или "Нет обоих"
#
# Алгоритм: идём по командам по порядку. Если команда не выполнилась,
# данные не меняем и идём дальше.
#
# Сравнение хранения:
#1) Два множества (выбрано). Добавить: проверить код в одном множестве
#и добавить туда. Статус: проверить код в двух множествах.

#2) Один словарь {код: {"instr": True, "allowed": False}}.

# Учёта два и они независимы, поэтому два множества проще.



def process(instr, allowed, commands):
    answers = []
    for command in commands:
        if command[0] == "status":
            code = command[1]

            instruction = False
            for x in instr:
                if x == code:
                    instruction = True

            alloweds = False
            for x in allowed:
                if x == code:
                    alloweds = True

            if instruction and alloweds:
                answers.append("Готов")
            elif instruction:
                answers.append("Нет допуска")
            elif alloweds:
                answers.append("Нет инструктажа")
            else:
                answers.append("Нет обоих")
        else:
            code = command[2]
            if command[1] == "instr":
                group = instr
            else:
                group = allowed

            size = len(group)
            if command[0] == "  add":
                group.add(code)
            else:
                group.discard(code)

            if len(group) != size:
                answers.append("да")
            else:
                answers.append("нет")
    return answers
a = ["Готов"]
b = process({"A1"}, {"A1"}, [
    ("status", "A1")])
print("Проверка 1:", a, b)

a = [True, False]
b = process(set(), set(), [
    ("add", "instr", "B1"),
    ("add", "instr", "B1")])
print("Проверка 2:", a, b)

a = [True, "Нет обоих"]
b = process({"C1"}, set(), [
    ("remove", "instr", "C1"),
    ("status", "C1")])
print("Проверка 3:",a, b)