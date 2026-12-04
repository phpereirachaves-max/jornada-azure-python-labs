print("bem vindo a loja Chaves pizzas")
nome = input("qual seu nome?")
print(nome)
idade = int(input("qual sua idade?"))
print (idade)
if idade >= 18:
    print("voce é de maior idade")
else:
    print("voce é de menor idade")
altura = input ("qual sua altura?")
print (altura)
sabor = input("qual pizza voce deseja?")
print("voce escolheu a pizza de", sabor)
pagamento = input("qual forma de pagamento voce desaja?")
print("voce escolheu pagar com",pagamento)
print(" resumo do pedido ")
print("sabor da pizza:",sabor)
print("forma de pagamento:",pagamento)
confirmar = input("desaja confirmar o pedido?")
if confirmar == "sim":
    print("pedido confitmado")
else:
    print("pedido cancelado")
print("obrigado por comprar na Chaves pizzas")