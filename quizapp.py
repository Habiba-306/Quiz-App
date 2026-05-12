import tkinter as tk
from tkinter import messagebox

quiz = [
    {
        "question": "What is the output of the following code: print(2 ** 3)?",
        "options": ["A. 5", "B. 6", "C. 8", "D. 9"],
        "answer": "C"
    },
    {
        "question": "Which of the following is a mutable data type in Python?",
        "options": ["A. Tuple", "B. List", "C. String", "D. Dictionary"],
        "answer": "B"
    },
    {
        "question": "What does the 'len()' function do in Python?",
        "options": ["A. Returns the size of a list", "B. Returns the number of elements in an object", "C. Returns the data type of an object", "D. Checks if the object is empty"],
        "answer": "B"
    },
    {
        "question": "Which method is used to add an element to the end of a list in Python?",
        "options": ["A. append()", "B. add()", "C. insert()", "D. extend()"],
        "answer": "A"
    },
    {
        "question": "What will the following code output: print(type('123'))?",
        "options": ["A. <class 'str'>", "B. <class 'int'>", "C. <class 'list'>", "D. <class 'float'>"],
        "answer": "A"
    },
    {
        "question": "What does the 'break' statement do in a loop?",
        "options": ["A. Continues to the next iteration", "B. Stops the loop immediately", "C. Exits the program", "D. Skips the current iteration"],
        "answer": "B"
    },
    {
        "question": "What is the correct syntax to declare a variable in Python?",
        "options": ["A. var x = 10", "B. x = 10", "C. int x = 10", "D. declare x as 10"],
        "answer": "B"
    },
    {
        "question": "Which function is used to convert a string to an integer in Python?",
        "options": ["A. int()", "B. str()", "C. convert()", "D. parseInt()"],
        "answer": "A"
    },
    {
        "question": "What will the following code output: print(3 + 4 * 2)?",
        "options": ["A. 14", "B. 11", "C. 7", "D. 20"],
        "answer": "B"
    },
    {
        "question": "Which of the following is NOT a valid Python keyword?",
        "options": ["A. break", "B. else", "C. function", "D. return"],
        "answer": "C"
    }
]

current = 0
score = 0
incorrect_questions = []  # List to store incorrect answers

root = tk.Tk()
root.title("Simple Quiz App")
root.geometry("400x300")

question_text = tk.StringVar()
option_texts = [tk.StringVar() for _ in range(4)]

question_label = tk.Label(root, textvariable=question_text, font=("Arial", 14), wraplength=350)
question_label.pack(pady=20)

def load_question():
    q = quiz[current]
    question_text.set(f"Q{current + 1}: {q['question']}")
    for i in range(4):
        option_texts[i].set(q["options"][i])

def handle_click(selected_option):
    global current, score
    correct = quiz[current]["answer"]
    if selected_option == correct:
        score += 1
    else:
        incorrect_questions.append(f"Q{current + 1}: {quiz[current]['question']} - Correct answer: {correct}\n")
    
    current += 1
    if current < len(quiz):
        load_question()
    else:
        summary = "\n".join(incorrect_questions)  # Adding new line for each incorrect question
        messagebox.showinfo("Quiz Complete", f"🎉 Your Score: {score}/{len(quiz)}\n\nIncorrect Answers:\n\n{summary}")
        root.destroy()

buttons = []
for i in range(4):
    btn = tk.Button(root, textvariable=option_texts[i], font=("Arial", 12),
                    command=lambda i=i: handle_click(chr(65 + i)))
    btn.pack(pady=5)
    buttons.append(btn)

load_question()

root.mainloop()
