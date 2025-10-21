# Controle de Temperatura de Servidores
# Leia 5 temperaturas e mostre a média delas.
# Use um laço para fazer as leituras e cálculos.

for t in range(5):
    t = float(input(f"Digite a temperatura {t + 1} : "))

média = (t + t + t + t + t) / 5
print(f"A sua média é : {média}")