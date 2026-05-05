# Joseph de jesús marroquin de leon
# Funciones
import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Joseph")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
print(Fore.RED )

def mcd(n, m):

    resta = 0
    while(m > 0):
        resta = m
        m = n % m
        n = resta
    return n

def mcm(n, m):

    if n > m:
        mayorQue = n
    else:
        mayorQue = m
    while (mayorQue % n != 0) or (mayorQue % m != 0):
        mayorQue += 1
    return mayorQue

print(mcd(24,36))
print(mcm(24,36))