from random import randint
print('Datorspēle \'uzmini skaitli\'.')
print('Dators"iedomājas"veselo skautli no 1 līdz 10.', end='\n\n')
print('Uzminiet Skaitli.')
Datora_skaitlis = randint(1,10)

neuzmineja = True
while neuzmineja: #kamēŗ neuzminēja, cikls ar pirmspārbaudi
    ievade = input('Ievadiet skaitli no 1 līdz 10 , ieskaitot 10: ')
    cilveka_skaitlis = int(ievade)
    if Datora_skaitlis < cilveka_skaitlis:
        print('neuzminējāt. Ievadiet lielāku skaitli.')
    else:
        neuzmineja = False
print('Uzminējat!!!')