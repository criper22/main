users = 'aboba'
users_password = '123aboba'

user = None
user_pass = None

log = None
pas = None

def login():
    log = input('Введите логин: ')
    pas = input('Введите пароль: ')
    if log == users and users_password == pas:
        print("Вы успешно авторизировались как :", log)
    elif log == user and pas == user_pass:
        print("Вы успешно авторизовались как: ", log)
    else:
        print("Ошибка авторизации.")
        print("Попробуйте ещё раз.")
    
def registration():
    global user
    
    global user_pas

    user = input("Придумайте логин: ")
    
    user_pas = input("Придумайте пароль: ")
    pas_2 = input("Повторите пароль: ")
    
    if user != users and user_pas == pas_2:
        print("Вы успешно зарегистрировались как: ", log)
    elif user != users and user_pas != pas_2:
        print("Вы неверно указали пароли, перепроверьте написание паролей.")
    elif user == users:
        print("Ошибка!")
        print("Такой логин уже занят, попробуйте придумать другой.")
    else:
        print("Ержан,Ержан вставай э, на работу пора.")
    return user, user_pas
    
def error():
    print("Ошибка!")
    print("Вы неверно выбрали операцию.")
    print("Попробуйте ещё раз.")

while True:
    print("Вы хотите залогиниться или зарегестрироваться?")
    print("Нажмите 1 для авторизации")
    print("Нажмите 2 для регистрации")
    vvod = int(input(": "))

    if vvod == 1:
        login()
    elif vvod == 2:
        registration()
    elif vvod != 1 and vvod != 2:
        error()