print ("--------------\033[33mДобро пожаловать!\033[38m--------------")
students = ["Tunar", "Shahin", "Omar"]
grades = [90, 75, 85]

def add_student():
    try:
        while True:
            name = input("Введите имя студента которого вы хотите добавить - ")
            if name in students:
                raise ValueError("Студент уже существует")
            elif name == '':
                raise ValueError("Введите имя!")
            elif name in students:
                print ("Такой студент уже есть !")
                menu()
            else:
                grade = int (input  ("Введите оценку студента -  "))
                if grade <= 0 or grade > 100:
                    print ("\t\t\033[31mВведите реальную оценку! ")
                    menu()
                else:
                    students.append(name)
                    grades.append(grade)
                    result = list(zip(students,grades))
                    print ("\t\033[32mУченик успешно добавлен! \n\033[38mСписок:")
                    for i in result:
                        print (i)

                    menu ()



    except ValueError:
        print ("\t\t\033[31mОшибка !")
        menu ()

    # except ValueError: ("\t\t\033[31mОШИБКА")



def show_student():
    result = list(zip(students,grades))
    k = 0
    for i in result:
        k += 1
        print (k,".   - ", i)
    menu()


def find_student():
    try:
        name = str (input("Введите имя студента - "))
        if name not in students:
            raise ValueError("Студент не найден")
        else:
            index = students.index(name)
            print(name, "-", grades[index])
    except ValueError:
        print ("\t\t\033[31mОШИБКА!")



def change_student():
    try:
        name = str (input ("Введите имя студента - "))
        if name not in students:
            print ("\033[31mCтудент не найден! ")
            menu()
        else:
            new_grade = int (input ("Введите новую оценку - "))
            if new_grade < 0 or new_grade > 100:
                print ("\033[31mОценка за пределом !")
            else:
                index = students.index(name)
                grades[index] = new_grade
                print ("\033[32mОперация прошла успешно! ")

            menu()
    except ValueError :
                print ("\t\t\033[31mОШИБКА!")







def del_student():
    try:
        name = str (input ("Введите имя студента - "))
        if name not in students:
            print ("\t\t\033[31mОШИБКА!")
            menu()
        elif name in students:
            index = students.index(name)
            students.pop(index)
            grades.pop(index)
            result = list(zip(students,grades))
            print (f"\033[32mОперация прошла успешно!  ")
            menu()
    except ValueError:
        print ("\t\t\033[31mОШИБКА")




def average_score():
    try:
        k = 0
        a = 0
        for i in grades:
            k += i
            a += 1
        sr = k // a
        print (f"Средний балл - {sr}")

    except ZeroDivisionError:
        print ("\t\t\033[31mНЕТ УЧЕНИКОВ/ОЦЕНОК!!!")


def best_student():
    k = 0
    for i in grades:
        if k < i:
            k = i
    index = grades.index(k)
    best_st = students[index]
    print ("Ученик - ",best_st, "\nбалл - ",k)
    menu()

def passed_students():
    passed =  []
    k = 0
    for i in grades:
        k += 1
        new = students[k-1]
        if i > 50:
            passed.append(new)
    print ("Ученики которые прошли --> ", passed)














       # print ("Список тех кто прошел --> ", passed)







def menu():
        print(f"""
**************\033[34mМеню программы\033[38m**************
        1. Добавить студента
        2. Показать всех студентов
        3. Найти студента
        4. Изменить оценку
        5. Удалить студента
        6. Средний балл
        7. Лучший ученик
        8. Вывести студентов которые прошли экзамен 
        0. Выход 
        """)
        try:
            Choice = int(input("vvedite cislo 0-8: "))
        except ValueError:
            print ()



        try:

            if Choice == 1:
                add_student()
            elif Choice == 2:
                show_student()
            elif Choice == 3:
                find_student()
            elif Choice == 4:
                change_student()
            elif Choice == 5:
                del_student()
            elif Choice == 6:
                average_score()
            elif Choice == 0:
                print ()
            elif Choice == 7:
                best_student()
            elif Choice == 8:
                passed_students()
            else:
                print ("Такого выбора нет.")
                menu()

        except UnboundLocalError:
            print ("\t\tВы не ввели число!")
        menu()






menu()
