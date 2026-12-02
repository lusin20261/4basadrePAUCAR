print ("======================================")
print ("            Mi Calculadora    ")
print ("======================================")

while True :
    print ("")
    print ("¿Qué operación deseas realizar ?")
    print ("1.sumar")
    print ("2.restar")
    print ("3.multiplicación")
    print ("4.división")
    print ("5.salir")
    print ("-----------------------------------")

    opcion = input("elige una opción : ")
    
    if opcion == input("1"):
        num1 = input("ingresa el primer numero :")
        num1 = int (num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int (num2)
        print("el resultado de la suma es:")