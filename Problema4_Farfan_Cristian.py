# Nombre: Cristian Farfan
# Curso: Fundamentos de Programación - 213022
# Fase 5 - Problema 4 - Videoteca digital

videoteca = [
    ["Avengers Endgame", 2019, 9, "Accion"],
    ["Dune 2", 2024, 9, "Ciencia Ficcion"],
    ["El Joker", 2019, 8, "Drama"],
    ["Spider-Man No Way Home", 2021, 8, "Accion"],
    ["Intensamente 2", 2024, 7, "Animacion"],
    ["Oppenheimer", 2023, 9, "Drama"],
    ["Avatar 2", 2022, 8, "Ciencia Ficcion"]
]

UMBRAL_CALIFICACION = 8
ANIO_LIMITE = 2020

def contar_titulos(matriz, umbral, anio_limite):
    contador = 0
    for titulo in matriz:
        if titulo[2] >= umbral and titulo[1] >= anio_limite:
            contador = contador + 1
    return contador

print("=== VIDEOTECA DIGITAL - PROBLEMA 4 ===")
for peli in videoteca:
    print(peli[0], "-", peli[1], "- Calificacion:", peli[2])

total = contar_titulos(videoteca, UMBRAL_CALIFICACION, ANIO_LIMITE)
print("")
print("Total de titulos que cumplen ambos criterios:", total)