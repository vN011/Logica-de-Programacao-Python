from dataclasses import dataclass
import os
os.system("cls")

@dataclass
class Cliente:
    # Nome da Variável : Tipo da Variável
    nome: str
    idade: int


# Solicitando Dados de um Cliente
cliente1 = Cliente("Marta", 30)

# Solicitando Dados de outro Cliente
cliente2 = Cliente("José", 40)

print(f"Nome: {cliente1.nome}")
print(f"Idade: {cliente1.idade}")

print(f"\nNome: {cliente2.nome}")
print(f"Idade: {cliente2.idade}")