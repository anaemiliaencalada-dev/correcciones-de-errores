import random

print("¡Bienvenido al juego 'Adivina el número'!")
print("Intenta adivinar un número entre 1 y 100.")

secret = random. randint (1, 100)
attempt = 0

while True:
  user_guess = int(input("Introduzca su número:")) #Te falto colocar el int, ya que cuando introducimos numeros, debe ser el int y despues el input
  attempt += 1
  
  if user_guess = secret: #Escribiste incorrectamente la variable de user_guess, ten en cuenta revisar antes de comprobar
    print("i Felicitaciones, adivinaste el numero! ")
    break
    
  elif user_guess > secret:
    print("Su numero es mayor que el objetivo.")
    
  elif user_guess ‹ secret:
    print("Su número es inferior al objetivo.")
