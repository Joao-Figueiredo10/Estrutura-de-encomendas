from sqlalchemy.orm import sessionmaker
from models import Cliente, Encomenda, LinhaEncomenda, Produto, db

Session = sessionmaker(bind=db)

def registar_cliente(c: Cliente):
    session = Session()

    try:
        cliente = session.query(Cliente).filter(Cliente.email == c.email).first()

        if cliente:
            raise ValueError("Já existe um cliente com este email!")

        session.add(c)
        session.commit()
        print("Cliente registado com sucesso!")
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

def registar_produto(p: Produto):
    with Session(bind = db) as session:
        session.add(p)
        session.commit()
        print("Produto registado com sucesso!")

def registar_encomenda(e: Encomenda):
    with Session(bind = db) as session:
        cliente = session.query(Cliente).filter(Cliente.id == e.cliente).first()
        if not cliente:
            raise ValueError("Não há nenhum cliente com o id indicado!")
        session.add(e)
        session.commit()
        print("Encomenda registada com sucesso!")

def registar_linha_encomenda(le: LinhaEncomenda):
    with Session(bind=db) as session:
        encomenda = session.query(Encomenda).filter(Encomenda.id == le.encomenda).first()
        if not encomenda:
            raise ValueError("Não há nenhuma encomenda com o id indicado!")
        produto = session.query(Produto).filter(Produto.id == le.produto).first()
        if not produto:
            raise ValueError("Não há nenhum produto com o id indicado!")
        preco_compra = produto.preco
        if le.preco_unit < preco_compra:
            raise ValueError("Preço de venda inferior ao preço da compra")
        session.add(le)
        session.commit()
        print("Linha inserida com sucesso!")
        
