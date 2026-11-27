#Dado tres numeros que representan la longitud de los lados de un triangulo calcule su superficie utilizando la formula del Heron

a= float(input("Ingrese el valor del primer lado: "))
b= float(input("Ingrese el valor del segundo lado: "))
c= float(input("Ingrese el valor del tercer lado: "))
if a+b>c and a+c>b and b+c>a:
#Calcular el semipermitro

    s= (a + b + c)/2
    
    area= (s(s-a)*(s-b)*(s-c))**0.5
    
    print(f"La superficie del triangulo es: {area:.2f} ")

else: 
    print("Los lados ingresados no pueden formar un triangulo")
    



