# Joseph de jesús marroquin de leon
# Funciones
import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Joseph")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
print(Fore.RED )

def factorial(n):
    num = 1
    for i in range(n):
        num *= i+1
    return num

print(factorial(4))
print(factorial(20))