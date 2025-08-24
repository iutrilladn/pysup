import string, sys
from os import system, name
from time import sleep
import random


if __name__ == "__main__":
    # cartas_por_ronda = 40
    cartas_por_ronda = 10
    ronda_actual     = 1
    numero_rondas    = 3
    diccionarios     = []
    puntos_derecha   = 0
    puntos_izquierda = 0
    palabras         = []
    palabras_juego   = []
    carta            = 0
    nombre_equipo_izquierda = "Izquierda"
    nombre_equipo_derecha   = "Derecha"
    print("Bienvenido a pysup")
    i=1
    while i < len(sys.argv):
        if sys.argv[i] == "-cartas":
            # Elige el numero de cartas por ronda
            cartas_por_ronda = int(sys.argv[i+1])
            i += 2
        elif sys.argv[i] == "-rondaactual":
            # Elige la ronda actual
            ronda_actual = int(sys.argv[i+1])
            i += 2
        elif sys.argv[i] == "-rondas":
            # Elige el numero de rondas
            numero_rondas = int(sys.argv[i+1])
            i += 2
        elif sys.argv[i] == "-izquierda":
            # Elige los diccionarios para jugar
            nombre_equipo_derecha = sys.argv[i+1]
            i += 2
        elif sys.argv[i] == "-derecha":
            # Elige los diccionarios para jugar
            nombre_equipo_izquierda = sys.argv[i+1]
            i += 2
        elif sys.argv[i] == "-diccionario":
            # Permite varios archivos separados por coma o repitiendo la opción
            archivos = sys.argv[i+1].split(',')
            diccionarios.extend([a.strip() for a in archivos if a.strip()])
            i += 2
            
    print(f"cartas_por_ronda: {cartas_por_ronda}")
    print(f"ronda_actual: {ronda_actual}")
    print(f"numero_rondas: {numero_rondas}")
    print(f"diccionarios: {diccionarios}")
    
    try:
        lineas = []
        for archivo_dicc in diccionarios:
            archivo = open(archivo_dicc)
            lineas += archivo.readlines()
        palabras = random.sample(lineas, cartas_por_ronda)
        palabras_juego = palabras.copy()
    except Exception as e:
        print(f"Error al cargar diccionario: {e}")
    
    # Todos los argumentos cargados. Empieza el juego
    while True:
        try:
            #Imprimir opciones
            if name == 'nt':
                _ = system('cls')
            else:
                _ = system('clear')
            
            # Confirmar si la lista esta completa
            if (len(palabras_juego) == 0):
                palabras_juego = palabras.copy()
                ronda_actual += 1

            print(f"RONDA: {ronda_actual}")
            print(f"{carta}/{cartas_por_ronda*numero_rondas}")
            print(f"{nombre_equipo_izquierda}: {puntos_izquierda} \t\t {nombre_equipo_derecha}: {puntos_derecha}\n")
            
            if (ronda_actual > numero_rondas):
                print("\n\nFin del juego!")
                if (puntos_derecha > puntos_izquierda):
                    print(f"Ganador equipo {nombre_equipo_derecha}")
                else:
                    print(f"Ganador equipo {nombre_equipo_izquierda}")
                break
            
            
            # Imprimie palabra previo al comando
            print(f"\t\t{palabras_juego[0]}")
            
            if (ronda_actual == 1):
                comando = input("\nA \t\t\t\t L\n\nG: Pasar\n").strip()
            else:
                comando = input("\nA: \t\t\t\t: L").strip()
            
            # Ejecutar comando
            comando_partes = comando.split()
            if not comando_partes:
                continue
            
            comando = comando_partes[0]
            argumentos = comando_partes[1:]
            
            
            if comando == "salir":
                break
            elif (comando == "A") or (comando == "a"):
                carta += 1
                puntos_izquierda+=1
                palabras_juego.pop(0)
            elif (comando == "L") or (comando == "l"):
                carta += 1
                puntos_derecha+=1
                palabras_juego.pop(0)
            elif (comando == "G") or (comando == "g"):
                palabras_juego.append(palabras_juego.pop(0))
            elif comando == "salir":
                break
            else:
                print(f"Comando erróneo: {comando}")
                
        except KeyboardInterrupt:
            print("\nCerrando juego")
            break