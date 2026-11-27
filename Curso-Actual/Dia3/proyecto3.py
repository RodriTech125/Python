# Analizador de textos

texto = input("Ingresa un texto: ")
letras =[]
texto = texto.lower()

letras.append(input("Ingrese la primera letra: ").lower())
letras.append(input("Ingrese la segunda letra: ").lower())
letras.append(input("Ingrese la tercera letra: ").lower())

print("\n")
print("CANTIDAD DE LETRAS")

texto.count(letras[0])
cantidad_letras1= texto.count(letras[0])
cantidad_letras2=texto.count(letras[1])
cantidad_letras3=texto.count(letras[2])

print(f"Hemos encontrado {cantidad_letras1} veces la letra {letras[0]}")
print(f"Hemos encontrado {cantidad_letras2} veces la letra {letras[1]}")
print(f"Hemos encontrado {cantidad_letras3} veces la letra {letras[2]}")

print("\n")
print("CANTIDAD DE PALABRAS")

palabras = texto.split()
print(f"Hemos encontrado {len(palabras)} palabras")

print("\n")
print("LETRA INICIAL Y LETRA FINAL")

letra_inicial = texto[0]
letra_final = texto[-1]
print(f"La primera letra es: {letra_inicial}")
print(f"La ultima letra es: {letra_final}")

print("\n")
print("TEXTO INVERTIDO")
palabras.reverse()
texto_invertido= " ".join(palabras)

print(f"El texto invertido es: {texto_invertido}")

print("\n")
print("BUSCAR LA PALABRA 'PYTHON'")
buscar_python = "python" in texto
dic= {True:"Si", False:"No"}
print(f"La palabra 'python' {dic[buscar_python]} se encuentra en el texto")






