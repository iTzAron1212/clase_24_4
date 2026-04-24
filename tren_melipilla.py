usuario=input("Ingrese tipo de usuario(Estudiante/Normal/Anciano):")
hora=input("Ingrese horario (Normal/Punta)")

if usuario=="Estudiante" and hora=="Normal":
    print("El total de la tarifa es:$490")
elif usuario=="Estudiante" and hora=="Punta":
    print("El total de la tarifa es:$590")
else:
    if usuario=="Normal" and hora=="Normal":
        print("El total de la tarifa es:$790")
    elif usuario=="Normal" and hora=="Punta":
        print("El total de la tarifa es:$890")
    else:
        if usuario=="Anciano" and hora=="Normal":
            print("El total de la tarifa es:$390")
        elif usuario=="Anciano" and hora=="Punta":
            print("El total de la tarifa es:$490")
print("Gracias por Viajar con nosotros")