print("Bienvenido al Cine!")
usuario=input("Ingrese Nombre De Usuario:")
contra=int(input("Ingrese Contraseña"))
clientes=input("Ingrese Tipo De Publico(Normal/Estudiante/AdultoM):")
sala=input("Ingrese tipo de Sala(Normal/3D/4DX)")
cantidad=int(input("Ingrese cantidad de entradas a comprar:"))
precio=0


if clientes=="Normal":
    if sala=="Normal":
        precio=5600
    elif sala=="3D":
        precio=7800
    elif sala=="4DX":
        precio=12000
elif clientes=="Estudiante":
    if sala=="Normal":
        precio=3400
    elif sala=="3D":
        precio=4800
    elif sala=="4DX":
        precio=7000
elif clientes=="AdultoM":
    if sala=="Normal":
        precio=2500
    elif sala=="3D":
        precio=3500
    elif sala=="4DX":
        precio=4800

sub_total=precio*cantidad
iva=sub_total*0.19
total= sub_total+iva

print("-" * 45)
print(f"El sub total es:{sub_total}")
print(f"El iva es{iva}")
print("-" * 45)
print(f"El total es:{total}")