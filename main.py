# Calificador de notas de 0 a 10

nota = float(input("ingresa la nota (0 a 10):"))

if nota < 0 or  nota > 10:
    print("nota invalivalida. debe estar entre 0 a 10.")

elif nota >= 9:
    print("calificacion: A (Exelente)")

elif nota >= 8:
    print("calificacion: B (Muy bien)")

elif nota >= 7:
    print("calificacion: C (bien)")

elif nota >= 6:
    print("calificacion: D regular)")

else:
    print("calificacion: F (Año perdido)")
    