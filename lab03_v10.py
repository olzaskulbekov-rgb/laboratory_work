#Лабораторная работа 3. v10

#Функция получает 3 типа данных:

#instr - список кодов с инструктажем
#permit - список кодов с допуском
#checked - список проверяемых кодов. Во всех списках возможны повторы.
#Выход: кортеж из 4 чисел (есть оба, только инструктаж, только допуск, нет ни одного).
#Каждый проверяемый код считается один раз.

#Способ 1: поиск в списках.
#Иду по проверяемым кодам, повторные пропускаю.
#ищу его в instr и в permit и прибавляю 1 к нужному счётчику.
#если проверяемые значения есть и в instr и permit записываю их в both
#если встречается только в одном то записываю к тому, в чем он встречается
#если не встречается вовсе но есть в проверке, идет в переменную none




def solve(instr, permit, checked):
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

            instruction = False
            for x in instr:
                if x == code:
                    instruction = True

            alloweds = False
            for x in permit:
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
b = solve(['A', 'B'], ['A', 'C'], ['A', 'B', 'B', 'C', 'D'])
print("Проверка 01:", a, b)

a = (0, 0, 1, 0)
b = solve([], ['A', 'B'], ['A'])
print("Проверка 02:", a, b)

a = (2, 0, 1, 1)
b = solve(['A', 'A', 'B'], ['A', 'A', 'B', 'C', 'C'], ['A', 'B', 'C', 'D', 'D'])
print("Проверка 03:", a, b)

