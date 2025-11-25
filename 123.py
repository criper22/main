task = ['Написать код.', 'Сделать до: 11:40.', 'Решить судьбу.', 'Сделать до: 18-ти летия.', 'Создать ядерный реактор.', 'Условие: не уничтожить землю.']
#          0                      1                     2                          3                4                       5
pon = None
aboba = 0
def show():
    while True:
        print('Выберите что вы хотите сделать: ')
        print('Показать все задачи/показать задачи по фильтрам?')
        choise = int(input('Введите 1 для показа всех задач/введите 2 для включения фильтра/введите 3 для возвращения в главное меню.'))
        if choise == 1:
            i = 0
            while i < len(task):
                print(task[i])
                i+= 1
        elif choise == 2:
            while True:
                zapros = input('Введите ключевые слова для фильтрации (например: "Написать код."): ')
                if zapros in task:
                    pon = task.index(zapros)
                    if pon % 2 != 0:
                        print (task[pon-1], task[pon])
                    elif pon % 2 == 0:
                        print (task[pon], task[pon+1])
                    print('Вы хотите продолжить поиск по фильтрам?')
                    hz = int(input('1 - да / 2 - нет : '))
                    if hz == 1:
                        print('Продолжаем поиск по фильтрам.')
                    elif hz == 2:
                        break
                else:
                    print('Вы что-то перепутали. Попробуйте ещё раз.')
        elif choise == 3:
            break
        else:
            print('Вы неверно указали операцию. Попробуйте снова.')

def create():
    while True:
        print('Вы решили создать задачу.')
        print('Введите задачу и условие для неё в формате: ')
        print('[Задача]')
        print('[Условие]')
        cre = input('Введите задачу: ')
        cre_ = input('Введите условие: ')
        task.append(cre)
        task.append(cre_)
        print('Вы успешно добавили задачу в список!')
        print('Хотите вернуться в главное меню?')
        zapr = int(input('1 - да/2 - нет : '))
        if zapr == 1:
            break

def update():
        while True:
            print ('Выберите задачу которую хотите обновить.')
            i = 0
            while i < len(task):
                print (task[i], task[i+1])
                i += 2
            vib = int(input('Введите номер задачи: '))
            if vib*2 > len(task):
                print('Вы неверно ввели номер задачи. Попробуйте ещё раз.')
            elif vib == 213:
                break
            else:
                vib = vib*2-2
                while True:
                    print ('Вы выбрали это? : ', task[vib], task[vib+1])
                    heze = int(input('1 - да, это / 2 - нет, не это : '))
                    if heze == 1:
                        while True:
                            print('Выберите что хотите изменить')
                            opat = int(input(' 1 - Задачу / 2 - условие / 3 - всё сразу: '))
                            if opat == 1:
                                print (task[vib])
                                red = input('Введите новую задачу: ')
                                task[vib] = red
                                print('Вы успешно отредактировали задачу.')
                                break
                            elif opat == 2:
                                print (task[vib+1])
                                red = input('Введите новое условие: ')
                                task[vib+1] = red
                                print('Вы успешно отредактировали условие задачи.')
                                break
                            elif opat == 3:
                                print (task[vib], task[vib+1])
                                red = input('Введите новую задачу: ')
                                redb = input('Введите новое условие: ')
                                task[vib] = red
                                task[vib+1] = redb
                                print('Вы успешно отредактировали задачу целиком.')
                                break
                            elif opat == 213:
                                break
                            else:
                                print('Вы неверно выбрали действие. Попробуйте ещё раз.')
                        break
                    elif heze == 2:
                        break
                    elif heze == 213:
                        break
                    else:
                        print('Вы неверно выбрали ответ. Попробуйте ещё раз.')
                    break
        


def delete():
    i = 0
    while i < len(task):
        print (task[i], task[i+1])
        i += 2
    gg = int(input('Выберите задачу которую хотите удалить: '))
    if gg*2 > len(task):
        print('Вы неверно ввели номер задачи. Попробуйте ещё раз.')
    elif gg == 213:
        break
    elif gg *2 <= len(task):
        print('')
        


while True:
    print('Добро пожаловать в "Список задач".')
    print('Чтобы просмотреть задачи - нажмите 1')
    print('Чтобы создать задачу - нажмите 2')
    print('Чтобы отредактировать задачу - нажмите 3')
    print('Чтобы удалить задачу - нажмите 4')
    oper = int(input('Введите номер операции которую хотите совершить: '))
    if oper == 1:
        show()
    elif oper == 2:
        create()
    elif oper == 3:
        update()
    elif oper == 4:
        delete()
    else:
        print('Вы неверно указали операцию. Попробуйте ещё раз.')
