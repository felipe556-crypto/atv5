original = input("Digite o valor original: ")
desconto = float(input("Digite o percentual de desconto: "))
valor_original = float(original.replace(',', '.'))
valor_desconto = valor_original * (desconto / 100)
valor_final = valor_original - valor_desconto
print(f"Valor original: R$ {valor_original:.2f}")
print(f"Desconto: R$ {valor_desconto:.2f}")
print(f"Valor final: R$ {valor_final:.2f}")