# Importar dependências
from src.infra import database
from sqlalchemy import Column, VARCHAR, CHAR, Integer

# Definir a classe ORM
class ClienteDB(database.Base):
    __tablename__ = 'tb_cliente'

# Definir colunas conforme a tabela
    id_cliente = Column(Integer, primary_key=True, autoincrement=True, index=True)
    nome = Column(VARCHAR(100), nullable=False)
    cpf = Column(CHAR(11), unique=True, nullable=False, index=True)
    telefone = Column(CHAR(11), nullable=False)

# Construtor da classe
    def __init__(self, id_cliente, nome, cpf, telefone):
        self.id_cliente = id_cliente
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone