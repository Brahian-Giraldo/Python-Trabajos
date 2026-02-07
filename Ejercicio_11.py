parcial1 = float(input("Ingrese la nota del parcial 1: "))
parcial2 = float(input("Ingrese la nota del parcial 2: "))
parcial3 = float(input("Ingrese la nota del parcial 3: "))

examen_final = float(input("Ingrese la nota del examen final: "))
trabajo_final = float(input("Ingrese la nota del trabajo final: "))

promedio = (parcial1 + parcial2 + parcial3) / 3

nota_final = (promedio * 0.55) + (examen_final * 0.30) + (trabajo_final * 0.15)

print("La calificación final es:", nota_final)
