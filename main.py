# PySide6: biblioteca que permite criar um layout
# Qt: framework que fornece infraestrutura gráfica

# sys: módulo que disponibiliza ferramentas relacionadas a execução do programa, como "sys.argv" e "sys.exit()"
import sys

# Importando módulos que vamos usar para construir a interface gráfica
# QApplication: gerencia a aplicação gráfica
# QWidget: componente gráfico básico
from PySide6.QtWidgets import QApplication, QWidget

# app =: guarda objeto criado numa variável
# QApplication: identifica a classe que queremos utilizar
# (sys.argv): fornece uma lista de argumentos para a inicialização e cria o objeto
app = QApplication(sys.argv)

janela = QWidget() # Guarda o objeto criado com a classe QWidget na varável janela
janela.setWindowTitle("Gerenciador de Rotina") # setWindowTitle: define o título da janela

tela = app.primaryScreen() # app.primaryScreen(): pega a tela principal
geometria = tela.availableGeometry() # availableGeometry: pega a área disponível da tela, excluindo áreas reservadas pelo sistema

largura = int(geometria.width() * 0.3) # Calculo que resulta em 30% da largura
altura = int(geometria.height() * 0.6) # Calculo que resulta em 60% da altura

janela.resize(largura, altura) # resize: redimensiona respectivamente a largura e altura
janela.show() # show: torna o widget visível

sys.exit(app.exec()) # Aqui o funcionamento do sódigo é encerrado