catalogo = [
    ["Titanic", 1997, 10, "Drama"],
    ["Avatar", 2009, 9, "Ciencia ficción"],
    ["Frozen", 2013, 8, "Animación"],
    ["Avengers: Endgame", 2019, 9, "Acción"],
    ["Soul", 2020, 8, "Animación"],
    ["Encanto", 2021, 9, "Animación"],
    ["Spider-Man: Sin camino a casa", 2021, 9, "Acción"],
    ["Barbie", 2023, 7, "Comedia"],
    ["Intensamente 2", 2024, 8, "Animación"],
]
calificacion_minima = 7
año_minimo = 2023

def contar_titulos(catalogo, calificacion_minima, año_minimo):
    total = 0
    for pelicula in catalogo:
        año = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= calificacion_minima and año >= año_minimo:
            total = total + 1
    return total

cantidad = contar_titulos(catalogo, calificacion_minima, año_minimo)

print("Total de títulos que cumplen ambos criterios:", cantidad)