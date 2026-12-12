# Лабораторная работа 4. Вариант 10

# Вход: solve(briefed, cleared, checked, excluded)

# briefed - список кодов, прошедших инструктаж
# cleared - список кодов с допуском,
# checked - список проверяемых кодов
# excluded - список исключённых кодов.
# Во всех списках возможны повторы.
# Выход: кортеж из 4 чисел (есть оба, только инструктаж, только допуск, нет ни одного). Каждый проверяемый код считается один раз.


def solve(briefed, cleared, checked, excluded):
    answers = []
    both = 0
    only_instr = 0
    only_permit = 0
    none = 0

    for code in checked:
        repeat = False
        for x in answers:
            if x == code:
                repeat = True

        if repeat == False:
            answers.append(code)

            excluded_code = False
            for x in excluded:
                if x == code:
                    excluded_code = True

            if excluded_code == False:
                instruction = False
                for x in briefed:
                    if x == code:
                        instruction = True

                alloweds = False
                for x in cleared:
                    if x == code:
                        alloweds = True

                if instruction and alloweds:
                    both = both + 1
                elif instruction:
                    only_instr = only_instr + 1
                elif alloweds:
                    only_permit = only_permit + 1
                else:
                    none = none + 1

    return (both, only_instr, only_permit, none)


a = (1, 1, 1, 1)
b = solve(['A', 'B'], ['A', 'C'], ['A', 'B', 'B', 'C', 'D'], [])
print("Проверка А:", a, b)


a = (0, 1, 1, 0)
b = solve(['A', 'B'], ['A', 'C'], ['A', 'B', 'B', 'C', 'D'], ['A', 'D'])
print("Проверка Б:", a, b)


a = (0, 0, 0, 1)
b = solve(['A', 'B'], ['A', 'C'], ['A', 'A', 'E'], ['A'])
print("Проверка В:", a, b)

