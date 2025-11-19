print("Bem-vindo ao Jogo de Adivinhação!")
print("As regras são simples. Eu vou pensar em um número e você tentará adivinhá-lo.")

import random
number = random.randint(1,10)
isGuessRight = False

while isGuessRight != True:
    guess = input("Adivinhe um número entre 1 e 10: ")
    if int(guess) == number:
        print("Você adivinhou {}. Está correto! Você venceu!".format(guess))
        isGuessRight = True
    else:
        print("Você adivinhou {}. Não é esse. Tente novamente.".format(guess))
        
print("Conte até 10!")

for x in range (0, 11):
    print(x)
