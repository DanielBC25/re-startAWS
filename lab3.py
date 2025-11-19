myString = "Isto é uma string."
print(myString)

print(type(myString))
print(myString + " é do tipo de dado " + str(type(myString)))

firstString = "água"
secondString = "queda"
thirdString = firstString + secondString
print(thirdString)

name = input("Qual é o seu nome? ")
print(name)

color = input("Qual é a sua cor favorita? ")
animal = input("Qual é o seu animal favorito? ")
print("{}, você gosta de {} e {}!".format(name, color, animal))
