from sqlalchemy.orm import sessionmaker
from models import *

Session = sessionmaker

def registar_cliente(c: Cliente):
    session = Session(bind = db)
    Cliente = Session.query(Cliente).filter(Cliente.email==c.email).first() # Linha ou None

    if cliente:
        raise ValueError("Já existe um cliente com este email!")
    session.add(c)
    session.commit()
    print("Cliente registado com sucesso!")
    session.close()

