# Joseph de jesús marroquin de leon
# Funciones
import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Joseph")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
print(Fore.RED )
def Palabras_Contadas(texto):

    texto = texto.split()
    palabras = {}
    for i in texto:
        if i in palabras:
            palabras[i] += 1
        else:
            palabras[i] = 1
    return palabras

def mas_repetidas(palabras):
    max_palabra = ''
    max_freq = 0
    for palabra, freq in palabras.items():
        if freq > max_freq:
            max_palabra = palabra
            max_freq = freq
    return max_palabra, max_freq

text = 'Como quieres que te quiera si el que quiero que me quiera no me quiere como quiero que me quiera'
print(Palabras_Contadas(text))
print(mas_repetidas(Palabras_Contadas(text)))