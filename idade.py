data_nascimento = input("Digite sua data de nascimento (DD/MM/AAAA): ")
from datetime import datetime
data_nascimento = datetime.strptime(data_nascimento, "%d/%m/%Y")
data_atual = datetime.now()
idade = data_atual.year - data_nascimento.year - ((data_atual.month, data_atual.day) < (data_nascimento.month, data_nascimento.day))
print(f"Sua idade é: {idade} anos")
idadeatual_dias = (data_atual - data_nascimento).days
print(f"Sua idade em dias é: {idadeatual_dias} dias")