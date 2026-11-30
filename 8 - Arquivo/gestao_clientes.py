from dataclasses import dataclass
import os
os.system("cls")

# Dados que serão Salvos.
arquivo = "gestao_clientes.csv"

# Classe para definir todos os dados do Cliente.
@dataclass
class Cliente:
    nome: str
    email: str
    telefone: str

# Função para salvar os dados dos clientes no arquivo gestao clientes.csv.
def salvar_cliente():
    print(" - Cadastrar Cliente - ")
    cadastrar = Cliente(
        nome = input("Digite seu Nome: "),
        email = input("Digite seu Email: "),
        telefone = input("Digite seu Telefone: ")
    )
    with open(arquivo, "a") as arquivo_clientes:
        arquivo_clientes.write(cadastrar.nome, cadastrar.email, cadastrar.telefone)
    print("Cliente cadastrado com Sucesso"!)
    ...