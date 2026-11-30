from random import *
classroom = dict()
while True:
    try:
        cnt_kyrs = int(input('Введите кол-во курсов: '))
        break
    except ValueError:
        print('Ошибка введите целое число')
c = 1
for i in range(cnt_kyrs):
    while True:
        try:
            j = int(input('Введите номер аудитории: '))
            break
        except ValueError:
            print('Ошибка введите целое число')
    classroom[c] = j
    c += 1
   
time = classroom.copy()
for i in time:
    while True:
        t = input('Введите время проведения курса: ')
        if len(t) == 5 and t[2] == ':' and t[:2].isdigit() and t[3:].isdigit() and\
           0 <= int(t[-2]) <= 5 and 0 <= int(t[0]) <= 2 and int(t[:2]) <= 23:
            break
        print('Ошибка')
    time[i] = t

d = dict()
for i in classroom:
    d[i] = classroom[i], time[i]
    
print(d)

while True:
    try:
        key_kyrs = int(input('Введите нужный номер курса: '))
        if key_kyrs in d:
            print(d[key_kyrs])
            break
    except ValueError:
        print('Такого нет, ошибка')


        
