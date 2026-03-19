from entidades.perro import Perro
from exceptions.perro_error import PerroError
from colorama import init, Fore
from txtanim import typewriter

init()
try:
    print("Ingresa el nombre del perro:")
    nombre = input()

    print("Ingresa el color del perro:")
    color = input()

    print("¿Cómo hace este perro?")
    onomatopeya = input()

    perro = Perro(nombre, color, onomatopeya)

    saludo = perro.saludar()
    #print(Fore.RED + saludo)
    typewriter("esto es propósito para que escriba mucho texto" + saludo, speed=0.05)

except ValueError:
    print("El valor es inválido")
except PerroError as ex:
    print(ex.mensaje)