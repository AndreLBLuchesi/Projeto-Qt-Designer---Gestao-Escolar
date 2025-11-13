from sqlalchemy import Column, Integer, String, Date
from persistencia.data_base import Base

class Turma(Base):
    __tablename__ = 'turma'
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    ano = Column(Integer)
    
    def __init__(self, id, nome, ano):
        self.id = id
        self.nome = nome
        self.ano = ano
        
    def __repr__(self):
        return f'{self.id} - {self.nome} ano:{self.ano}'