import random
print("===jogo do numero secreto===")
secreto = random.randint(1,10)
tentativas = int(input(" digite um nomero entre 1 a 10: "))
while tentativas != secreto:
    print(" voce errou, tente novamente!")
    tentativas = int(input("digite um numero entre 1 a 10: "))
print("parabens voce acertou o numero secreto!")

import random
print("fase 3")
print("===jogo do numero secreto===")
secreto = random.randint(1,30)
tentativas = int(input(" digite um nomero entre 1 a 30: "))
while tentativas != secreto:
    print(" voce errou, tente novamente!")
    tentativas = int(input("digite um numero entre 1 a 30: "))
print("parabens voce acertou o numero secreto!")



