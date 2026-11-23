from dataclasses import dataclass
import os
os.system("cls")

@dataclass
class Cliente:
    nome: str
    idade: int
    telefone: int
    endereco: str


for i in range(2):
    dados_do_cliente = Cliente(
        nome = input("\nDigite seu Nome: "),
        telefone = int(input("Digite seu Telefone: ")),
        idade = int(input("Digite seu Email: ")),
        endereco = input("Digite seu Endereço: ")
    )
os.system("cls")