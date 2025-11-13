
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class DataBase:
    nome_base_dados: str
    engine: Engine
    sessao: Session
   
    def __init__(self, nome_base_dados:str = 'meu_banco.db'):
        self.nome_base_dados = nome_base_dados
        # definir qual banco de dados e o nome
        self.engine = create_engine(f'sqlite:///{nome_base_dados}', echo=False)
        self.criarBaseDados()
        self.criarSessao()
   
    def criarBaseDados(self):
        # Cria o banco de dados
        # metadata_obj = MetaData(bind=self.engine)
        # Base = declarative_base(metadata=metadata_obj)
        Base.metadata.create_all(self.engine)
       
    def criarSessao(self):
        Session = sessionmaker(bind=self.engine)
        self.sessao = Session()
       
    def inserir(self, entidade):
        self.sessao.add(entidade) #Para salvar basta adicionar o objeto na sessão
        self.sessao.commit() #efetua a gravação de dados no banco
   
    def inserirTodos(self, entidades: list):
        self.sessao.add_all(entidades)
        self.sessao.commit()
       
    def remover(self, entidade):
        self.sessao.delete(entidade)
        self.sessao.commit()

    def atualizarDados(self):
        self.sessao.commit()
       
    def carregarPorId(self, classe: type, id:int ):
        return self.sessao.get(classe, id)
   
    def carregarRegistros(self, classe: type):
        return self.sessao.query(classe)