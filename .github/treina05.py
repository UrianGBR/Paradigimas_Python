valores = []
while True:
    valor = float(input("Digite o valor para sacar(0 para encerrar)"))
    if valor == 0:
        break
    else:
        valores.append(valor)
print("valores sacados:", valores)
print("total sacado:", sum(valores))
        