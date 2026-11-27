print("=== GUERRER0 BURGUERS ===\n")
menu= {
    "Simple": 12000,
    "Clasica": 15000,
    "Especial": 18000,
    "La doble":25000,
    "La triple": 35000
}

cliente= input("Nombre del cliente: ")
producto= input("Nombre del producto: ")
cantidad= int(input("Numero de cantidad: "))

precio= menu[producto]
total= precio*cantidad

print("\n=== TICKET ===")
print(f"Nombre del cliente: {cliente}")
print(f"Nombre del producto: {producto}")
print(f"Cantidad: {cantidad}")
print(f"Total de precios: {total}")
print("\n")






