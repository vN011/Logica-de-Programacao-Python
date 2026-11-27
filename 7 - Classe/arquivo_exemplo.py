from dataclasses import dataclass
import os
os.system("cls")

@dataclass
class Clientes:
    nome: str
    idade: int
    altura: float

quantidade_clientes = 2

lista_clientes = []

for i in range(quantidade_clientes):
    novo_cliente = Clientes(
        nome = input("\nDigite seu Nome: "),
        idade = int(input("Digite sua Idade: ")),
        altura = float(input("Digite sua Altura: "))
    )
    lista_clientes.append(novo_cliente)

# Salvando em um arquivo.
    arquivo = "dados_clientes.csv"
    with open(arquivo, "w") as arquivo_clientes:
        for cliente in lista_clientes:
            arquivo_clientes.write(f"{cliente.nome}, {cliente.idade}, {cliente.altura}\n")

    print("Cliente salvo com Sucesso!\n")