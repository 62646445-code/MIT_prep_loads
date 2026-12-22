angulo=int(input("Angulo objetivo 0-180:"))

if angulo < 0 or angulo > 180:
    print ("ERROR: Fuera de rango seguro")
elif angulo < 90:
    print ("Mover a la base izquierda")
elif angulo > 90:
    print ("Mover a la base derecha")
else:
    print ("Posicion centrada")