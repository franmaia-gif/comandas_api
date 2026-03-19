# Importar as dependências
from src.infra import database
from sqlalchemy import Column, VARCHAR, Integer, DECIMAL, BLOB

# Definir a classe ORM
class ProdutoDB(database.Base):
    __tablename__ = 'tb_produto'

# Definir colunas conforme a tabela
    id_produto = Column(Integer, primary_key=True, autoincrement=True, index=True)
    nome = Column(VARCHAR(100), nullable=False)
    descricao = Column(VARCHAR(200), nullable=True)
    foto = Column(BLOB, nullable=False)
    valor_unitario = Column(DECIMAL(11, 2), nullable=False)

# Construtor da classe
    def __init__(self, id_produto, nome, descricao, foto, valor_unitario):
      self.id_produto = id_produto
      self.nome = nome
      self.descricao = descricao
      self.foto = foto
      self.valor_unitario = valor_unitario