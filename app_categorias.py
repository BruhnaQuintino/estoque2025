from  sqlalchemy import Engine, select
from sqlalchemy.orm import Session
from models import Categoria

from models import Categoria


def listar(engine : Engine):
    with Session(engine) as session:
        sentence = select(Categoria)
        registro = session.execute(sentence).scalars()
        print("id, nome, produto")
        for categoria in registro:
            print(f"{categoria.id}, {categoria.nome}, {len(categoria.lista_de_produtos)}, "f"{categoria.dta_cadastro}, {categoria.dta_atualizacao}")
def adicionar(engine : Engine):
    with Session(engine) as session:
        nome = input("Digite seu nome: ")
        categoria = Categoria()
        categoria.nome = nome
        session.add(categoria)
        try:
            session.commit()
        except:
            print("Erro ao adicionar")
        else:
            print("Adicionado com sucesso")

def modificar(engine):
    with Session(engine) as session:
        sentenca = select(Categoria).order_by(Categoria.nome)
        categorias = session.execute(sentenca).scalars()
        dicionario = dict()
        contador = 1
        for categoria in categorias:
            print(f"{contador}. {categoria.nome}")
            dicionario[contador] = categoria.id
            contador += 1

        id = int(input("Digite o id do categoria: "))
        categoria = session.get_one(Categoria, dicionario[id])

        nome = input("Digite seu nome: ")
        categoria.nome = nome

        try:
            session.commit()
        except:
            print("Erro ao atualizar")
        else:
            print("categoria atualizada com sucesso")


def deletar(engine):
    with Session(engine) as session:
        sentenca = select(Categoria).order_by(Categoria.nome)
        categorias = session.execute(sentenca).scalars()
        dicionario = dict()
        contador = 1
        for categoria in categorias:
            print(f"{contador}. {categoria.nome}")
            dicionario[contador] = categoria.id
            contador += 1

        id = int(input("Digite o id da categoria a ser removida: "))
        categoria = session.get_one(Categoria, dicionario[id])

        nome = input("Digite seu nome: ")
        categoria.nome = nome

        try:
            session.commit()
        except:
            print("Erro ao remover")
        else:
            print("categoria removida")