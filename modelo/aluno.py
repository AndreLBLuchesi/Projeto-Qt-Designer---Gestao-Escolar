

from sqlalchemy import Column, Integer, String, Date
from persistencia.data_base import Base

# matricula, nome, cpf, data_nascimento,
# gênero, município
class Aluno(Base):
    __tablename__ = 'aluno'
    matricula = Column(Integer, primary_key=True)
    nome = Column(String)
    cpf = Column(String)
    data_nascimento = Column(Date)
    genero = Column(String)
    municipio = Column(String)
    
    def __init__(self, matricula: int, nome: str, cpf: str,
                  data_nascimento: Date, genero: str, municipio:str):
        self.matricula = matricula
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        self.genero = genero
        self.municipio = municipio
        
    
    def __repr__(self):
        return self.nome
