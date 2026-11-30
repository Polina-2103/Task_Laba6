from random import *
while True:
    try:
        m = int(input('Введите колличество строк в списке:'))
        break
    except ValueError:
        print('Введите целое число')
while True:
    try:
        n = int(input('Введите колличество столбцов:'))
        break
    except ValueError:
        print('Введите целое число')
L = []
for i in range(n):
    L.append([randint(10, 99) for i in range(m)])
for i in L:
    print(*i)

min_el = L[0][0]
stroka = 0
stolb = 0
cnt_strok_i = 0
for i in L:
    cnt_stolb_j = 0
    for j in i:
        if min_el > j:
            min_el = j
            stroka = cnt_strok_i
            stolb = cnt_stolb_j
        cnt_stolb_j += 1
    cnt_strok_i += 1
L.pop(stroka)
cnt = 0
for i in L:
    L[cnt].pop(stolb)
    cnt += 1
print('Изменено:')
for i in L:
    print(*i)
  
        
        
    


    
