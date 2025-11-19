userReply = input("Você precisa enviar um pacote? (Digite sim ou não) ")
if userReply == "sim":
    print("Nós podemos ajudar você a enviar esse pacote!")
else:
    print("Por favor, volte quando precisar enviar um pacote. Obrigado.")
        
userReply = input("Você gostaria de comprar selos, comprar um envelope ou fazer uma cópia? (Digite selos, envelope ou copia) ")
if userReply == "selos":
    print("Temos muitos modelos de selos para você escolher.")
elif userReply == "envelope":
    print("Temos muitos tamanhos de envelopes para você escolher.")
elif userReply == "copia":
    copies = input("Quantas cópias você gostaria? (Digite um número) ")
    print("Aqui estão {} cópias.".format(copies))
else:
    print("Obrigado, volte sempre.")
