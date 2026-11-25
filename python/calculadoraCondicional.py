print("============================")
print("      mi calculadora        ")
print("============================")

while True :
    print("")
    print("¿Qué operación deseas realizar")
    print("1. Sumar")  
    print("2. Restar")
    print("3.Multtiplicación")
    print("4.División")
    print("5.Salir")
    print("========================")

    opcion = input("Elige una opcion:")

    if opcion == "1":
       num1 = input("Ingresa el primer número:")
       num1 = int (num1)
       num2 = input ("Ingresa el segundo número:")
       num2 = int (num2) 
    print("El resultado de la suma es:", num1+num2)

    elif opcion == "2"
   