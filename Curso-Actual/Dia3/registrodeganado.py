print("ESTANCIA SAN RAFAEL")

nombre = input("Nombre del animal: ")
raza = input("Raza: ")
peso = float(input("Peso en kg: "))
precio = float(input("Precio por kg: "))

animal = {
    "nombre": nombre,
    "raza": raza,
    "peso": peso,
    "precio": precio
}

valor = peso * precio

print("\nFICHA DEL ANIMAL")
print(f"Nombre: {animal['nombre']}")
print(f"Raza: {animal['raza']}")
print(f"Peso: {animal['peso']} kg")
print(f"Valor estimado: {valor:,.0f} Gs.")