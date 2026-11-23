from dataclasses import dataclass
import os
os.system("cls")

# Crie uma classe para os dados de um Cliente.
# Dados; Nome, Telefone e Email.

@dataclass
class Cliente:
    nome: str
    telefone: int
    email: str
    
    # Função dentro da classe
    
    def mostrar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Telefone: {self.telefone}")
        print(f"Email: {self.email}")
        print("="*30)


lista_clientes = []

for i in range(2):
    dados_do_cliente = Cliente(
        nome = input("\nDigite seu Nome: "),
        telefone = int(input("Digite seu Telefone: ")),
        email = input("Digite seu Email: ")
    )
    lista_clientes.append(dados_do_cliente)
os.system("cls")

print("\n - Exibindo Dados do Cliente - ")
for Cliente in lista_clientes:
    print(f"Nome: {Cliente.nome}")
    print(f"Telefone: {Cliente.telefone}")
    print(f"Email: {Cliente.email}")
    print("="*15)
