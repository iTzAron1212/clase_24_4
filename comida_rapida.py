print("Bienvenido a FoodGood")
nombre = input("Indíqueme su nombre: ")

print("\nSeleccione un Combo:")
print("1 - Big Gloton")
print("2 - Tocomples Full")
print("3 - Fajitas Taliban")
print("4 - Papas US Love")

combo = input("Ingrese opción (1-4): ")
tamano = input("Tamaño (Normal/XL): ").lower()
cant_combo = int(input("¿Cuántos combos?: "))

precio_combo = 0

if combo == "1":
    precio_combo = 6500 if tamano == "normal" else 8900
elif combo == "2":
    precio_combo = 3000 if tamano == "normal" else 4500
elif combo == "3":
    precio_combo = 2400 if tamano == "normal" else 3200
elif combo == "4":
    precio_combo = 1450 if tamano == "normal" else 2400

print("\n¿Desea Bebida?")
print("1 - Normal $1200")
print("2 - Grande $2300")
print("3 - XL $3200")

op_bebida = input("Seleccione: ")
cant_bebida = int(input("¿Cuántas bebidas?: "))

precio_bebida = 0

if op_bebida == "1":
    precio_bebida = 1200
elif op_bebida == "2":
    precio_bebida = 2300
elif op_bebida == "3":
    precio_bebida = 3200

total_combos = precio_combo * cant_combo
total_bebidas = precio_bebida * cant_bebida

subtotal = total_combos + total_bebidas
iva = int(subtotal * 0.19)
total = subtotal + iva

print("\n" + "-"*45)
print("Cantidad de productos:", cant_combo + cant_bebida)
print("Total: $", subtotal)
print("IVA: $", iva)
print("-"*45)
print("Total final: $", total)