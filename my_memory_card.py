from PyQt5.QtCore import Qt #подключаем модули
from PyQt5.QtWidgets import QButtonGroup, QApplication, QWidget, QGroupBox, QPushButton, QLabel, QVBoxLayout, QHBoxLayout, QRadioButton, QMessageBox
from random import shuffle, randint

class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

app = QApplication([]) #создаем приложение
my_wind = QWidget() #создаем окно
my_wind.setWindowTitle('Memory card') #название окна
my_wind.move(100,100) #сместить окно в точку
my_wind.resize(600,300) #изменить размер

btn_OK = QPushButton('Ответить') #кнопка
lb_question = QLabel('Чему равна атомная масса урана?') #вопрос

#Создаем вопросы
RadioGroupBox = QGroupBox('Варианты ответов:') #группа вопросов
rbtn1 = QRadioButton('1')
rbtn2 = QRadioButton('1')
rbtn3 = QRadioButton('1')
rbtn4 = QRadioButton('1')

RadioGroup = QButtonGroup()
RadioGroup.addButton(rbtn1)
RadioGroup.addButton(rbtn2)
RadioGroup.addButton(rbtn3)
RadioGroup.addButton(rbtn4)

#Ответы
AnsGroupBox = QGroupBox('Результаты теста')
lb_result = QLabel("Правильно или неправильно")
lb_correct = QLabel("Правильный ответ будет тут")

#расположение элементов
line_res = QVBoxLayout()
line_res.addWidget(lb_result, alignment=(Qt.AlignLeft | Qt.AlignTop))
line_res.addWidget(lb_correct, alignment= Qt.AlignHCenter)
AnsGroupBox.setLayout(line_res)


#задаем расположение элементов в группе вопросов 
line1_gr = QHBoxLayout() #горизонт линия
line2_gr = QVBoxLayout() #вертикал линия
line3_gr = QVBoxLayout() #вертикал линия
line2_gr.addWidget(rbtn1)
line2_gr.addWidget(rbtn2)
line3_gr.addWidget(rbtn3)
line3_gr.addWidget(rbtn4)

line1_gr.addLayout(line2_gr)
line1_gr.addLayout(line3_gr)

RadioGroupBox.setLayout(line1_gr)
RadioGroupBox.show() #скрыть
AnsGroupBox.hide()


#расположение эелементов в окне
line1_win = QHBoxLayout() #горизонт линия
line2_win = QHBoxLayout() #горизонт линия
line3_win = QHBoxLayout() #горизонт линия

line1_win.addWidget(lb_question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
line2_win.addWidget(RadioGroupBox)
#новое
line3_win.addStretch(1)
line3_win.addWidget(btn_OK, stretch=2)
line3_win.addStretch(1)

#cоздаем главную вертикальную линию
line_main = QVBoxLayout()

#Размещаем объекты
line_main.addLayout(line1_win, stretch = 2)
line_main.addLayout(line2_win, stretch = 8)
line_main.addStretch(1)
line_main.addLayout(line3_win, stretch = 1)
line_main.addStretch(1)
line_main.setSpacing(8) 
#пробелы между содержимым
line2_win.addWidget(AnsGroupBox)

answers = [rbtn1, rbtn2, rbtn3, rbtn4]

my_wind.score = 0 
my_wind.total = 0 

def show_result():
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText("Следующий вопрос")

def show_question():
    RadioGroupBox.show()
    AnsGroupBox.hide()
    btn_OK.setText("Ответить")
    RadioGroup.setExclusive(False) 
    rbtn1.setChecked(False)
    rbtn2.setChecked(False)
    rbtn3.setChecked(False)
    rbtn4.setChecked(False)
    RadioGroup.setExclusive(True)


def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    lb_question.setText(q.question)
    lb_correct.setText(q.right_answer)
    show_question()

def show_correct(res):
    lb_result.setText(res)
    show_result()

def check_answer():
    if answers[0].isChecked():
        show_correct("Правильно!")
        my_wind.score += 1
        print("Статистика \n -Всего вопросов: ", my_wind.total, "\n - Правильных ответов:", my_wind.score)
        print('Рейтинг: ', (my_wind.score / my_wind.total * 100), "%")
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            show_correct("Неправильно!")
            print('Рейтинг: ', (my_wind.score / my_wind.total * 100), "%")


def next_question():
    num = randint(0, len(question_list) - 1)
    my_wind.total += 1 
    print("Статистика \n -Всего вопросов: ", my_wind.total, "\n - Правильных ответов:", my_wind.score)
    q = question_list[num]
    ask(q)

def click_OK():
    if btn_OK.text() == "Ответить":
        check_answer()
    else:
        next_question()

question_list = []
question_list.append(Question("Вопрос", "прав ответ", "1", "2", "3"))
question_list.append(Question("Вопрос", "прав ответ2", "12", "22", "32"))
question_list.append(Question("Вопрос", "прав ответ3", "13", "23", "33"))
question_list.append(Question("Вопрос", "прав ответ4", "14", "24", "34"))


btn_OK.clicked.connect(click_OK)
next_question()
my_wind.setLayout(line_main)
my_wind.show()
app.exec() 



















