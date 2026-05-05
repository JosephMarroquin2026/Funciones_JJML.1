# Joseph de jesús marroquin de leon
# Funciones
import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Joseph")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
print(Fore.RED )

def circle_area(radio):
    pi = 3.1415
    return pi*radio**2

def cilinder_volume(radio, altura):

    return circle_area(radio)*altura

print(cilinder_volume(3,5))