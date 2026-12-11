from sqlalchemy import ForeignKey, create_engine, event, Column, Integer, String, Float, Boolean, Date
from sqlalchemy.orm import sessionmaker, declarative_base
from datetime import datetime
import json

db = create_engine("sqlite:///encomendas.db")
Base = declarative_base()

@event.listens_for(db,"connect")
def enable_foreign_keys(dbapi_connection,connection_record):
    cursor = dbapi_connection.cursor() 
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


class Cliente(Base):
    __tablename__ = "clientes"

    id = Column("id", Integer, primary_key=True)
    nome = Column("nome", String(100), nullable=False)
    email = Column("email", String(100), nullable=False, unique=True)
    telefone = Column("telefone", String(9), nullable=False)

    def __init__(self, nome, email, telefone):
        self.nome = nome
        self.email = email
        self.telefone = telefone

    def __str__(self):
        return f"Cliente(id={self.id}, nome='{self.nome}', email='{self.email}', telefone='{self.telefone}')"

class Produto(Base):
    __tablename__ = "produtos"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    produto = Column("produto", String(75), nullable=False) 
    descricao = Column("descricao", String(255))
    preco = Column("preco", Float(precision=2))
    stock = Column("stock", Integer, default = 100)

    def __init__(self, produto, descricao, preco, stock=100):
        self.produto = produto
        self.descricao = descricao
        self.preco = preco
        self.stock = stock

    def __str__(self):
        return f"{self.produto} (stock: {self.stock})"

class Encomenda(Base):
    __tablename__ = "encomendas"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    data = Column("data", Date)
    cliente = Column("cliente", Integer, ForeignKey("clientes.id"))
    estado = Column("estado", String(20), default="Pendente")   

    def __init__(self, data, cliente, estado="Pendente"):
        self.cliente = cliente
        self.data = data
        self.estado = estado

    def __str__(self):
        return f"Encomenda(id={self.id}, data={self.data}, cliente={self.cliente}, estado='{self.estado}')"

    def json(self):
        return {
            "data_encomenda": self.data_encomenda,
            "cliente": self.cliente,
        }

    @classmethod
    def estado_em_execucao(cls):
        Ssession = sessionmaker
        with session (bind=db) as session:
            sql = session.query(cls).filter(cls.estado == "Em execução")
            lista_encomendas = []


        
class LinhaEncomenda(Base):
    __tablename__ = "linhas_encomenda"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    produto = Column("produto", ForeignKey("produtos.id"))
    preco_unitario = Column("preco_unitario", Float(precision=2), nullable=False)
    encomenda_id = Column("encomenda_id", Integer, ForeignKey("encomendas.id"), nullable=False)
    quantidade = Column("quantidade", Integer)

    def __init__(self, encomenda_id, produto_id, quantidade, preco_unitario):
        self.encomenda_id = encomenda_id
        self.produto_id = produto_id
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario

    def __str__(self):
        return f"LinhaEncomenda(id={self.id}, encomenda_id={self.encomenda_id}, produto_id={self.produto_id}, quantidade={self.quantidade}, preco_unitario={self.preco_unitario})"
