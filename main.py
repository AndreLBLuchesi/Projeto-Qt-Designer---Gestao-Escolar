from datetime import date
from PySide6.QtWidgets import*
from sqlalchemy import Date
from modelo.aluno import Aluno
from modelo.curso import Curso
from persistencia.data_base import DataBase
from visao.cad_aluno import Ui_Dialog
from visao.tela_inicial import Ui_MainWindow
from visao.list_aluno import Ui_Form
import sys

class TelaListAlunos(QWidget, Ui_Form):
    def __init__(self):
        super(TelaListAlunos, self).__init__()
        self.setupUi(self)
        self.setWindowTitle('Lista de Alunos')
        
        self.pushButton_adicionar.clicked.connect(self.abrirTelaCadAlunos)
        self.pushButton_editar.clicked.connect(self.abrirTelaCadAlunos)
        self.carregarAlunos()
        
    
    def abrirTelaCadAlunos(self):
        if self.tabela.currentItem() != None:
            matricula = self.tabela.currentItem().text(0)
            print(f'matricula: {matricula}')
            self.w = TelaCadAluno(self, matricula)
        else:
            self.w = TelaCadAluno(self)
        
        self.w.show()
        
    def carregarAlunos(self):
        self.tabela.clear()
        dadosCarregados:list[Aluno] = db.carregarRegistros(Aluno) #aqui carrega os alunos do banco de dados
        items = []
        for al in dadosCarregados:
            item = [str(al.matricula), al.nome, al.cpf, 
                    al.genero, al.data_nascimento.__str__(), al.municipio ]
            items.append(QTreeWidgetItem(item))
        self.tabela.insertTopLevelItems(0, items)

class TelaCadAluno(QDialog, Ui_Dialog):
    def __init__(self, telaListAlunos: TelaListAlunos, aluno_matricula: str = None):
        super(TelaCadAluno, self).__init__()
        self.setupUi(self)
        self.setWindowTitle('Cadastro de Aluno')
        self.telaListAlunos = telaListAlunos
        self.aluno_matricula = aluno_matricula
        
        self.carregarAluno()
        self.accepted.connect(self.salvar)
    
    def carregarAluno(self):
        if self.aluno_matricula == None:
            return
            
        aluno_carregado:Aluno = db.carregarPorId(Aluno, self.aluno_matricula)
        print(f'Aluno carregado: {aluno_carregado}')
        if aluno_carregado != None:
            self.txt_matricula.setText(str(aluno_carregado.matricula))
            self.txt_nome.setText(aluno_carregado.nome)
            self.txt_cpf.setText(aluno_carregado.cpf)
            self.comboBox_genero.setCurrentText(aluno_carregado.genero)
            self.dateEdit_data_nascimento.date().setDate(aluno_carregado.data_nascimento.year,
                                                         aluno_carregado.data_nascimento.month,
                                                         aluno_carregado.data_nascimento.day)
            self.comboBox_municipio.setCurrentText(aluno_carregado.municipio)
    
    def salvar(self):
        print(f'matricula aluno: {self.aluno_matricula}')
        print(self.txt_nome.text())
        print(self.txt_cpf.text())
        print(self.comboBox_genero.currentText())
        
        dt = self.dateEdit_data_nascimento.date().getDate()
        dt_nasc = date(dt[0], dt[1], dt[2])
      
        print(dt_nasc)
        print(self.comboBox_genero.currentText())
        print(self.comboBox_municipio.currentText())
        
        
        if self.aluno_matricula == None or self.aluno_matricula == '':
            #salvar aluno no banco de dados
            al = Aluno(None, self.txt_nome.text(), self.txt_cpf.text(),
                    dt_nasc, self.comboBox_genero.currentText(), 
                    self.comboBox_municipio.currentText())
            
            db.inserir(al)
        else:
            aluno_edit :Aluno = db.carregarPorId(Aluno, self.aluno_matricula)
            aluno_edit.nome = self.txt_nome.text()
            aluno_edit.cpf = self.txt_cpf.text()
            aluno_edit.data_nascimento = dt_nasc
            aluno_edit.genero = self.comboBox_genero.currentText()
            aluno_edit.municipio = self.comboBox_municipio.currentText()
            
            db.atualizarDados()
        
        self.telaListAlunos.carregarAlunos()
        
                

class TelaInicial(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(TelaInicial, self).__init__()
        self.setupUi(self)
        self.setWindowTitle('Sistema de Gestão Escolar')
        
        self.button_alunos.clicked.connect(self.abrirTelaListAlunos)
    
    def abrirTelaListAlunos(self):
        self.w = TelaListAlunos()
        self.w.show()
        
if __name__ == '__main__':
    #instaciar a variável DataBase e criar a tabelas do Banco de dados
    db = DataBase()
    # al = Aluno(None, 'André', '111', date(1990,1, 1), 'Masculino', 'Quedas do Iguaçu' )
    # db.inserir(al)
    curso = Curso(id=None, nome='Informática Integrado ao Ensino Médio')
    db.inserir(curso)
    app = QApplication(sys.argv)
    window = TelaInicial()
    window.show()
    app.exec()
    