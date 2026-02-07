precio1 = float(input("Ingrese el precio del artículo 1: "))
cantidad1 = int(input("Ingrese la cantidad del artículo 1: "))

precio2 = float(input("Ingrese el precio del artículo 2: "))
cantidad2 = int(input("Ingrese la cantidad del artículo 2: "))

precio3 = float(input("Ingrese el precio del artículo 3: "))
cantidad3 = int(input("Ingrese la cantidad del artículo 3: "))

precio4 = float(input("Ingrese el precio del artículo 4: "))
cantidad4 = int(input("Ingrese la cantidad del artículo 4: "))

subtotal = (precio1 * cantidad1) + (precio2 * cantidad2) + (precio3 * cantidad3) + (precio4 * cantidad4)
iva = subtotal * 0.19
total = subtotal + iva

print("Subtotal:", subtotal)
print("IVA (19%):", iva)
print("Total a pagar:", total)
