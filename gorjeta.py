
conta = float(input("Digite o valor da conta:"))


porcentagem = float(input("Digite a porcentagem da gorjeta: "))


gorjeta = conta * (porcentagem / 100)


print(f"Gorjeta: R$ {gorjeta:.2f}")
print(f"Total com gorjeta: R$ {conta + gorjeta:.2f}")