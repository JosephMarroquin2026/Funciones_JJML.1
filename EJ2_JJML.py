# Joseph de jesús marroquin de leon
# Funciones
import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Joseph")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
print(Fore.RED )


def saludo():
    nombre= str(input("Ingresa tu nombre: "))
    print("¡Hola", nombre, "!")
    
saludo()