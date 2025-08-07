from unittest import case

from sqlalchemy import create_engine

import app_categorias
from config import read_config

if __name__ == '__main__':
    config = read_config()
    engine = create_engine(url=config.url_bd, echo=False)

    while True:
        print("Menu")
        print("===================")
        print("1. listar caterogia")
        print("2. adicionar catergia")
        print("3. modificar catergia")
        print("0. Finalizar")
        print("====================")


        opcao = int(input("Digite 1: "))
        match opcao:
            case "1":
                app_categorias.listar(engine)

            case "2":
                app_categorias.adicionar(engine)

            case "3":
                app_categorias.modificar(engine)

            case "0":
                exit(0)

        while True:
            print("Menu")
            print("===================")
            print("1. listar produto")
            print("2. adicionar catergia")
            print("3. modificar catergia")
            print("0. Finalizar")
            print("====================")

            opcao = int(input("Digite 1: "))
            match opcao:
                case "1":
                    app_categorias.listar(engine)

                case "2":
                    app_categorias.adicionar(engine)

                case "3":
                    app_categorias.modificar(engine)

                case "0":
                    exit(0)