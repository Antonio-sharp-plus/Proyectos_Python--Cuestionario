from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"


class TkUI:

    def __init__(self, qb: QuizBrain):
        self.quiz = qb

        self.root = Tk()
        self.root.title("Quizzler")
        self.root.configure(width=400, height=500, bg=THEME_COLOR, padx=30, pady=20)

        self.score_label = Label(text=f"Score: {self.quiz.score}", fg="white", bg=THEME_COLOR, pady=20)
        self.score_label.grid(row=0, column=1)

        self.canvas = Canvas(width=350, height=250, bg="white")
        self.canvas.grid(column=0, row=1, rowspan=2, columnspan=2, pady=20)
        self.question_text = self.canvas.create_text(175, 125, width=330, text="", font=("Arial", 20, "italic"),
                                                     fill=THEME_COLOR)

        self.true_image = PhotoImage(file="images/true.png")
        self.true_button = Button(image=self.true_image, highlightthickness=0, command=self.check_answer_ui_true)
        self.true_button.grid(column=0, row=3, pady=20)

        self.false_image = PhotoImage(file="images/false.png")
        self.false_button = Button(image=self.false_image, highlightthickness=0, command=self.check_answer_ui_false)
        self.false_button.grid(column=1, row=3, pady=20)

        self.next_question_ui()

        self.root.mainloop()

    def next_question_ui(self):
        if self.quiz.still_has_questions():
            new_text = self.quiz.next_question()
            self.canvas.configure(background="white")
            self.canvas.itemconfig(self.question_text, text=new_text, fill=THEME_COLOR)
        else:
            self.canvas.itemconfig(self.question_text, text="There are no more questions.", fill=THEME_COLOR)
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")

    def check_answer_ui_true(self):
        self.true_button.config(state="disabled")
        self.false_button.config(state="disabled")
        if self.quiz.check_answer("True") is True:
            self.feedback(0)
            self.score_label.configure(text=f"Score: {self.quiz.score}")
        else:
            self.feedback(1)

    def check_answer_ui_false(self):
        self.true_button.config(state="disabled")
        self.false_button.config(state="disabled")
        if self.quiz.check_answer("False") is True:
            self.feedback(0)
            self.score_label.configure(text=f"Score: {self.quiz.score}")
        else:
            self.feedback(1)

    def feedback(self, result):
        if result == 0:
            self.canvas.configure(background="green")
        else:
            self.canvas.configure(background="red")

        self.root.after(1000, self.next_question_ui)
        self.true_button.config(state="normal")
        self.false_button.config(state="normal")
