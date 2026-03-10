saldo = float(input("Informe o saldo da conta:"))
deposito = float(input("Informe o saldo do deposito:"))

saldo += deposito

print("Novo saldo:", saldo)

orcamento = float(input("Informe o orçamento:"))
gasto = float(input("Informe o gasto:"))
orcamento -= gasto
print("orçamento restante:", orcamento)

estoque = int(input("Informe o estoque no inicio do dia:"))
quantidade = int(input("Informe a quantidade vendida ao final do dia:"))
estoque -= quantidade
print("estoque final:", estoque)

numero = int(input("Informe um numero:"))
numero *= 3
print("Resultado:", numero)

horas = float(input("Informe uma quantidade de horas:"))
horas /= 24
print("Quantidade em dias:", horas)

minutos = int(input("Informe os minutos:"))
minutos //= 60
print("Horas inteiras:", minutos)

segundos = int(input("Informe os segundos:"))
segundos //= 60
print("minutos inteiro:", segundos)

estoque = int(input("Informe o valor do estoque:"))
vendas = int(input("Informe o valor da venda:"))
reposicao = int(input("Informe a quantidade de reposta"))

estoque -= vendas
vendas += reposicao
reposicao %= 6

print("Resultado final:", estoque)