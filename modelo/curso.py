
from sqlalchemy import Column, Integer, String, Date
from persistencia.data_base import Base

class Curso(Base):
    __tablename__ = 'curso'
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    
    def __init__(self, id, nome ):
        self.id = id
        self.nome = nome
        
    def __repr__(self):
        return f'{self.id} - {self.nome}'