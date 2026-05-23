from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout, QRadioButton, QGroupBox
from random import shuffle

app = QApplication([])
app.cur_question = -1
app.points = 0

cur_question = ''

global result, answer, q_text, answers, question_list

class Question():
    def __init__(self, question, right, wrong1, wrong2, wrong3):
        self.question = question
        self.right = right
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

def show_answer():
    RadioGroupBox.hide()
    answer_group.show()
    if app.cur_question == len(question_list) - 1:
        ans_bttn.setText('Завершить')
    else:
        ans_bttn.setText('Следующий вопрос') 

def show_question():
    answer_group.hide()
    RadioGroupBox.show()
    ans_bttn.setText('Ответить') 
    
    for buttn in answers:
        buttn.setCheckable(False)

    for buttn in answers:
        buttn.setCheckable(True)

def start_test():
    if ans_bttn.text() == 'Ответить':
        if ans_buttn1.isChecked() or ans_buttn2.isChecked() or ans_buttn3.isChecked() or ans_buttn4.isChecked():
            check_answer()
    else:
        next_question()

def ask(q: Question):
    q_text.setText(q.question)
    shuffle(answers)
    
    answers[0].setText(q.right)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)

    show_question()
        

def check_answer():
    if ans_bttn.text() == 'Ответить':
        show_answer()
    else:
        show_question()
    if answers[0].isChecked():
        show_correct('Правильно!', answers[0].text())
        app.points += 1
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            show_correct('Неправильно!', answers[0].text())


def show_correct(is_right, right):
    result.setText(is_right)
    answer.setText(right)

question_list = list()
question_list.append(Question('2+2?', '4', '3', '2', '56'))
question_list.append(Question('Как переводится self?', 'себя', 'тебя', 'свой', 'твой'))
question_list.append(Question('Кто открыл Америку?', 'Колумб', 'Ивлев', 'Купер', 'Пушкин'))
shuffle(question_list)

def next_question():
    app.cur_question += 1
    if app.cur_question < len(question_list):
        cur_question = question_list[app.cur_question]
        ask(cur_question)
    else:
        answer_group.hide() 
        ans_bttn.setText('Заново')

        q_text.setText('Спасибо за прохождение теста!\nРезультат:' + str(app.points) + '/' + str(len(question_list)))
        
        app.points = 0
        app.cur_question = -1

        if ans_bttn.isChecked():
            shuffle(question_list)
            next_question()
            ans_bttn.clicked.connect(start_test)
        
#Создание окна
main_win = QWidget()
main_win.setWindowTitle('Memory Card')
main_win.resize(300, 150)

#Вопрос и кнопка ответа
ans_bttn = QPushButton('Ответить')
q_text = QLabel('Вопрос')


#Группа ответов
answer_group = QGroupBox('Результат')
result = QLabel('Правильно/Неправильно', alignment=Qt.AlignCenter)
answer = QLabel('Ответ')
ansline = QVBoxLayout()

answer_group.setLayout(ansline)

ansline.addWidget(result)
ansline.addWidget(answer)

#Группа вопросов
RadioGroupBox = QGroupBox('Варианты ответов')

ans_buttn1 = QRadioButton('1')
ans_buttn2 = QRadioButton('2')
ans_buttn3 = QRadioButton('3')
ans_buttn4 = QRadioButton('4')

line1 = QVBoxLayout()
line2 = QHBoxLayout()
line3 = QHBoxLayout()

line1.addLayout(line2)
line1.addLayout(line3)
RadioGroupBox.setLayout(line1)

line2.addWidget(ans_buttn1)
line2.addWidget(ans_buttn2)
line3.addWidget(ans_buttn3)
line3.addWidget(ans_buttn4)

#Добавление элементов на main_layout
main_layout = QVBoxLayout()
main_layout.addWidget(q_text, alignment=Qt.AlignCenter) 
main_layout.addWidget(answer_group)
main_layout.addWidget(RadioGroupBox)
main_layout.addWidget(ans_bttn, alignment=Qt.AlignCenter)
answer_group.hide()

main_win.setLayout(main_layout)

answers = [ans_buttn1, ans_buttn2, ans_buttn3, ans_buttn4]

next_question()

ans_bttn.clicked.connect(start_test)

main_win.show()
app.exec_()
