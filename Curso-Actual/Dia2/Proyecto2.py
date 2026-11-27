nombre = input("¿Cual es tu nombre?: ")
ventas= float(input("¿Cuanto has vendido este mes?: "))
comisiones= ventas*13/100
comisiones= round(comisiones,2)
print(f"Hola {nombre}, tu comision es {comisiones}")
