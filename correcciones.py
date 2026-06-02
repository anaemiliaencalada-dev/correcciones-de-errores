def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b #Aqui te equivocaste de variable, debes colocar las mismas que determias para restar.

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

for i in range(4): #El range es 4, para que muestre todos los numeros, pues contamos desde el cero hasta el 4to numero
    print("Operacion numero:", i)

numero1 = int(input("Ingrese el primer numero: ")) #Aqui debes colocar int, para que te permita colocar numeros en la consola
numero2 = int(input("Ingrese el segundo numero: "))

print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

opcion = input("Seleccione una opcion: ")

if opcion == "1": #Te olvidaste de colocar comillas, debes ponerlas, pues es el numero que escribes y se guarda
    resultado = sumar(numero1, numero2)
    print("Resultado:", resultado)

elif opcion == "2":
    resultado = restar(numero1, numero2)
    print("Resultado:", resultado)

elif opcion == "3":
    resultado = multiplicar(numero1, numero2)
    print("Resultado", resultado)

elif opcion == "4":
    if numero2 != 0: #Debes colocar ! para que pueda dividirse y sea diferente a 0, para que se pueda dividir con el segundo numero
        resultado = dividir(numero1, numero2)
        print("Resultado:", resultado)
    else:
        print("No se puede dividir entre cero")

else:
    print("Opcion invalida")

for x in range(1, 6):
    print("Gracias por usar la calculadora")
