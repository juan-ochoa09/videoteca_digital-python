"""
problema 4 - videoteca digital
fase 5 - evaluacion final POA
autor: juan jose ochoa londoño
grupo: 549
"""

videoteca = [
    ["inception", 2010, 8.8, "ciencia ficcion"],
    ["Dune: Parte Dos", 2024, 8.5, "Ciencia ficcion"],
    ["Oppenheimer", 2023, 8.3, "Drama"],
    ["Spider-Man: Across the Spider-Verse", 2023, 8.6, "Animacion"],
    ["Interstellar", 2014, 8.7, "Ciencia ficcion"],
    ["The Batman", 2022, 7.8, "Accion"],
    ["Intensamente 2", 2024, 7.6, "Animacion"],
    ["Avatar: The Way of Water", 2022, 7.5, "Ciencia ficcion"]
]


def contar_peliculas(matriz, umbral, año_limite):

    contador = 0

    for pelicula in matriz:
        calificacion = pelicula[2]
        año = pelicula[1]

        if calificacion >= umbral and año >= año_limite:
            contador += 1

    return contador


def solicitar_umbral():

    while True:
        try:
            valor = float(input("ingrese la calificacion minima (1 a 10): "))
            if 1 <= valor <= 10:
                return valor
            print("error: la calificacion debe estar entre 1 y 10.")
        except ValueError:
            print("error: ingrese un numero valido.")


def solicitar_año():
    while True:
        try:
            valor = int(input("ingrese el año limite: "))
            if 1888 <= valor <= 2100:
                return valor
            print("error: ingrese un año entre 1888 y 2100")
        except ValueError:
            print("error: ingrese un año entero valido.")


def main():
    print("=========== VIDEOTECA DIGITAL ==========")
    print("catalogo disponible:", len(videoteca), "peliculas")

    umbral = solicitar_umbral()
    año_limite = solicitar_año()

    total = contar_peliculas(videoteca, umbral, año_limite)

    print("\n========== RESULTADO ==========")
    print("calificacion minima:", umbral)
    print("año limite", año_limite)
    print("cantidad de peliculas que cumplen ambos criterios", total)


if __name__ == "__main__":
    main()
