from sqlalchemy import Engine, select
from sqlalchemy.orm import Session

from models import Produto




def listar(engine: Engine):
    with Session(engine) as session:
        sentence = select(Produto)
        registro = session.execute(sentence).scalars()
        print("id, nome, produto")
        for produto in registro:
            print(
                f"{produto.id}, {Produto.nome}, {len(Produto.lista_de_produto)}, "f"{Produto.dta_cadastro}, {Produto.dta_atualizacao}")


def adicionar(engine: Engine):
    with Session(engine) as session:
        nome = input("Digite seu nome: ")
        produto = Produto()
        produto.nome = nome
        session.add(produto)
        try:
            session.commit()
        except:
            print("Erro ao adicionar")
        else:
            print("Adicionado com sucesso")


def modificar(engine):
    with Session(engine) as session:
        sentenca = select(Produto).order_by(Produto.nome)
        produto = session.execute(sentenca).scalars()
        dicionario = dict()
        contador = 1
        for produto in produto:
            print(f"{contador}. {produto.nome}")
            dicionario[contador] = produto.id
            contador += 1

        id = int(input("Digite o id do produto: "))
        produto = session.get_one(Produto, dicionario[id])

        nome = input("Digite seu nome: ")
        produto.nome = nome

        try:
            session.commit()
        except:
            print("Erro ao atualizar")
        else:
            print("produto atualizado com sucesso")


def deletar(engine):
    with Session(engine) as session:
        sentenca = select(Produto).order_by(Produto.nome)
        produto = session.execute(sentenca).scalars()
        dicionario = dict()
        contador = 1
        for produto in produto:
            print(f"{contador}. {produto.nome}")
            dicionario[contador] = produto.id
            contador += 1

        id = int(input("Digite o id do produto a ser removida: "))
        produto = session.get_one(Produto, dicionario[id])

        nome = input("Digite seu nome: ")
        produto.nome = nome

        try:
            session.commit()
        except:
            print("Erro ao remover")
        else:
            print("produto removida")