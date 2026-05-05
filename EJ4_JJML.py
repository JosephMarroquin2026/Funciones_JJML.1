# Joseph de jesús marroquin de leon
# Funciones
import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Joseph")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
print(Fore.RED )

def Iva(cantidad, porcentaje=21):
    cantidad = float(input("Ingresa la cantidad: "))
    porcentaje = int(input("Ingresa el porsentaje: ")) 
    return cantidad + cantidad*porcentaje/100

print(Iva(1000,10))
print(Iva(1000))