hombres = int(input("Ingrese la cantidad de hombres: "))
mujeres = int(input("Ingrese la cantidad de mujeres: "))

total = hombres + mujeres

porcentajeHombres = (hombres * 100) / total
porcentajeMujeres = (mujeres * 100) / total

print("Porcentaje de hombres:", porcentajeHombres, "%")
print("Porcentaje de mujeres:", porcentajeMujeres, "%")
