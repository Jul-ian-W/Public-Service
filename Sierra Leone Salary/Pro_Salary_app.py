from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QLineEdit, QVBoxLayout, QWidget
#from PySide6.QtCore import QVB

import sys
from salary_calculator import SL_salary as calc

class Salary_app(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Salary calc')

        self.basic_entry = QLineEdit()
        self.basic_entry.setPlaceholderText('enter basic salary in new leones')

        #label_basic = QLabel()
        self.other_allowances_entry = QLineEdit()
        self.other_allowances_entry.setPlaceholderText('enter sum total of other allowances in new leones')

        self.press_me = QPushButton('Get Take home')
        self.press_me.clicked.connect(self.get_salary)


        self.take_home =  QLineEdit()
        self.take_home.setDisabled(True)


        salary_layout = QVBoxLayout()
        salary_layout.addWidget(self.basic_entry)
        salary_layout.addWidget(self.other_allowances_entry)
        salary_layout.addWidget(self.press_me)
        salary_layout.addWidget(self.take_home)

        container = QWidget()
        container.setLayout(salary_layout)


        self.setCentralWidget(container)


    def get_salary(self):
        salary_basic = float(self.basic_entry.text())
        salary_oa = float(self.other_allowances_entry.text())

        calculator = calc(salary_basic, salary_oa)

        self.take_home.setText(str(calculator.paye_aftertax()[0]))
        
        #return(calculator.paye_aftertax()[0])
        #print(calculator.paye_aftertax())       

        #self.salary_amount = calc(salary_basic_input(), salary_basic_input())






    # def salary_basic_input(self, input):
    #     return(input)
    #     # calc.basic = input
    #     # return(calc.basic)


    # def salary_other_allowances_input(self, input):
    #     return(input)
    

        
    

    

    def get_take_home(self):
        calc.paye_aftertax

    
        






app = QApplication(sys.argv)
window = Salary_app()
window.show()

app.exec()





