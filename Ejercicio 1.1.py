# Leer los catetos de un triángulo rectángulo e imprimir el valor de su hipotenusa

import math #Importamos el valor matematico
cateto1= float(int(input("Ingrese el valor del primer cateto: " )))
cateto2= float(int(input("Ingresa el valor del segundo cateto: ")))

Hipotenusa= math.sqrt(cateto1**2 + cateto2**2)
print(f"El valor de la hipotenusa es: {Hipotenusa}")





