pe=1
ter=1

print("Pedido N°1")
Ced = input("Ingrese Cedula del Cliente: ")
Nom_c = input("Ingrese Nombre del Cliente: ")
Dom_c= input("Ingrese Domicilio del Cliente: ")
Tel_c = input("Ingrese Telefono del Cliente: ")
Sub=0
while pe == 1 and ter <= 5 :
    print("1° Encebollado 3$ ")
    print("2° Arroz Marino 8$ ")
    print("3° Bollo de Albacora 2.50$ ")
    print("4° Bolon Mixto 2.50$ ")
    print("5° Arroz con Menestra y Carne  3.50$ ")
    print("6° Cazuela Mixta  4$ ")
    print("7° Camaron Apanado  6$  ")
    Ped=0
    Ped = input("ingrese que plato desea ordenar: ")
    if Ped == "1":
      Sub = Sub + 3
    elif Ped == "2":
        Sub = Sub + 8
    elif Ped == "3":
        Sub = Sub + 2.50
    elif Ped == "4":
        Sub = Sub + 2.50
    elif Ped == "5":
        Sub = Sub + 3.50
    elif Ped == "6":
        Sub = Sub + 4
    elif Ped == "7":
        Sub = Sub + 6
    else:
        print("Opcion no valida")  
    
    mul = input("cuantos platos en total desea ordenar: ")
    subtotal = Sub * int(mul)
    ter = ter + 1  
    pe= int(input("Desea agregar otro plato? 1=Si 2=No"))

IVA = subtotal * 0.15
print("\nFactura del Cliente")
print(f"Nombre del Cliente: {Nom_c}")
print(f"Cedula del Cliente: {Ced}")
print(f"Domicilio del Cliente: {Dom_c}")
print(f"Telefono del Cliente: {Tel_c}") 
print(f"Subtotal: ${subtotal:.2f}")
print(f"IVA: ${IVA:.2f}")
print(f"Total: ${subtotal + IVA:.2f}")

  
 


