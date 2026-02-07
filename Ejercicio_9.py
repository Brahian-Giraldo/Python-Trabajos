sueldoBase = float(input("Ingrese el sueldo base: "))

venta1 = float(input("Ingrese el valor de la venta 1: "))
venta2 = float(input("Ingrese el valor de la venta 2: "))
venta3 = float(input("Ingrese el valor de la venta 3: "))

comision = (venta1 + venta2 + venta3) * 0.10
total = sueldoBase + comision

print("Total de comisiones:", comision)
print("Total a recibir en el mes:", total)
