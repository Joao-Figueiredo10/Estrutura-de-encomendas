from sqlalchemy.orm import sessionmaker
from models import Cliente, Encomenda, Produto, db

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
