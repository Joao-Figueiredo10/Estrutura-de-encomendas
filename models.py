from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, Date
from sqlalchemy.orm import sessionmaker, declarative_base

db = create_engine("sqlite:///encomendas.db")
Base = declarative_base()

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
    id = Column("id", Integer, primary_key=True)
    nome = Column("nome", String(100), nullable=False)
    descricao = Column("descricao", String(255), nullable=False)
    preco = Column("preco", Float, nullable=False)
    stock = Column("stock", Integer, nullable=False)

    def __init__(self, nome, descricao, preco, stock):
        self.nome = nome
        self.descricao = descricao
        self.preco = preco
        self.stock = stock

    def __str__(self):
        return f"Produto(id={self.id}, nome='{self.nome}', descricao='{self.descricao}', preco={self.preco}, stock={self.stock})"

class Encomenda(Base):
    __tablename__ = "encomendas"
    id = Column("id", Integer, primary_key=True)
    data = Column("data", Date, nullable=False)
    cliente_id = Column("cliente_id", Integer, nullable=False)
    estado = Column("estado", String(20), nullable=False, default="Pendente")   

    def __init__(self, data, cliente_id, estado="Pendente"):
        self.cliente_id = cliente_id
        self.data = data
        self.estado = estado

    def __str__(self):
        return f"Encomenda(id={self.id}, data={self.data}, cliente_id={self.cliente_id}, estado='{self.estado}')"

class LinhaEncomenda(Base):
    __tablename__ = "linhas_encomenda"
    id = Column("id", Integer, primary_key=True)
    quantidade = Column("quantidade", Integer, nullable=False)
    preco_unitario = Column("preco_unitario", Float, nullable=False)
    encomenda_id = Column("encomenda_id", Integer, nullable=False)
    produto_id = Column("produto_id", Integer, nullable=False)

    def __init__(self, encomenda_id, produto_id, quantidade, preco_unitario):
        self.encomenda_id = encomenda_id
        self.produto_id = produto_id
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario

    def __str__(self):
        return f"LinhaEncomenda(id={self.id}, encomenda_id={self.encomenda_id}, produto_id={self.produto_id}, quantidade={self.quantidade}, preco_unitario={self.preco_unitario})"
