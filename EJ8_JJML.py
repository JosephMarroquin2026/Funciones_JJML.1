# Joseph de jesús marroquin de leon
# Funciones
import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Joseph")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
print(Fore.RED )

def square(lista):

    list = []
    for i in lista:
        list.append(i**2)
    return list

def statistics(lista):
    stat = {}
    stat['media'] = sum(lista)/len(lista)
    stat['varianza'] = sum(square(lista))/len(lista)-stat['media']**2
    stat['desviacion tipica'] = stat['varianza']**0.5
    return stat

print(statistics([1, 2, 3, 4, 5]))
print(statistics([2.3, 5.7, 6.8, 9.7, 12.1, 15.6]))