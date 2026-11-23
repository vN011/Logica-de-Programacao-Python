from dataclasses import dataclass
import os
os.system("cls")

@dataclass
class Cliente:
    # Nome da Variável : Tipo da Variável
    nome: str
    idade: int

lista_clientes = []

# Solicitando Dados de dois Clientes
for i in range(2):
    dados_do_cliente = Cliente(
        nome = input("\nDigite seu Nome: "),
        idade = int(input("Digite sua Idade: "))
    )
    lista_clientes.append(dados_do_cliente)

print("\n - Exibindo Dados - ")
for cliente in lista_clientes:
    print(f"Nome: {cliente.nome}")
    print(f"Idade: {cliente.idade}")
    print("="*15)