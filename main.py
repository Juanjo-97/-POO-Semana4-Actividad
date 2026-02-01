def menu():
    print("Menu")
    print("1.- Saludar")
    print("2.- Salir")
    opcion = input("Ingrese su opcion: ")
    return opcion

while True:
    choise = menu()
    if choise == "1":
        print("Saludo")
    elif choise == "2":
        break
    else:
        print("Opcion invalida")
