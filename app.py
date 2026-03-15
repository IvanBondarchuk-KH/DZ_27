import tkinter as tk
import random

# root=tk.Tk()
# root.title("My App")
# root.geometry("600x400")
# label=tk.Label(root,text="Hello this is my app")
# label.pack(pady=20, padx=20)
# root.mainloop()
# def click():
#     label.config(text="Button Clicked!")
# root=tk.Tk()
# root.title("My App")
# root.geometry("600x400")
# label=tk.Label(root,text="Click the button")
# label.pack(pady=20, padx=20)
# button=tk.Button(root,text="Click Me", command=click, bg="blue", fg="white", font=("Arial", 14))
# button.pack(pady=10)
# root.mainloop()

# def add():
#     result=float(entry1.get())+float(entry2.get())
#     label_result.config(text="Result: "+str(result))
# root=tk.Tk()
# root.title("Simple Calculator")
# root.geometry("500x400")
# entry1=tk.Entry(root, font=("Arial", 14), width=10, justify="center")
# entry1.pack(pady=10)
# entry2=tk.Entry(root, font=("Arial", 14), width=10, justify="center")
# entry2.pack(pady=10)
# button=tk.Button(root, text="Add", command=add, bg="green", fg="white", font=("Arial", 14))
# button.pack(pady=10)
# label_result=tk.Label(root, text="Result: ", font=("Arial", 14))
# label_result.pack(pady=10)
# root.mainloop()

# def add():
#     result=float(entry1.get())+float(entry2.get())
#     label_result.config(text="Result: "+str(result))
# root=tk.Tk()
# root.title("Simple Calculator")
# root.geometry("500x400")
# entry1=tk.Entry(root, font=("Arial", 14), width=10, justify="center")
# entry1.pack(pady=10)
# entry2=tk.Entry(root, font=("Arial", 14), width=10, justify="center")
# entry2.pack(pady=10)
# button=tk.Button(root, text="Add", command=add, bg="green", fg="white", font=("Arial", 14))
# button.pack(pady=10)
# label_result=tk.Label(root, text="Result: ", font=("Arial", 14))
# label_result.pack(pady=10)
# root.mainloop()

# def check_guess():
#     global attempts
#     guess = int(entry_guess.get())
#     attempts += 1
#     if guess > random_number:
#         label_result.config(text=f"{guess} is too big! Try again. Attempts: {attempts}")
#         root.title("Too Big")
#     elif guess < random_number:
#         label_result.config(text=f"{guess} is too small! Try again. Attempts: {attempts}")
#         root.title("Too Small")
#     else:
#         label_result.config(text=f"Correct! {guess} is the number! Attempts: {attempts}")
#         root.title("Correct!")
# def generate_number():
#     global random_number, attempts
#     random_number = random.randint(1, 100)
#     attempts = 0
#     label_result.config(text="Guess the number!")
#     root.title("Random Number Generator")
# root = tk.Tk()
# root.title("Random Number Generator")
# root.geometry("400x300")
# random_number = random.randint(1, 100)
# attempts = 0
# entry_guess = tk.Entry(root, font=("Arial", 14), width=10, justify="center")
# entry_guess.pack(pady=10)
# button_check = tk.Button(root, text="Check", command=check_guess, font=("Arial", 14))
# button_check.pack(pady=10)
# button_generate = tk.Button(root, text="New Number", command=generate_number, font=("Arial", 14))
# button_generate.pack(pady=10)
# label_result = tk.Label(root, text="Guess the number!", font=("Arial", 14))
# label_result.pack(pady=20)
# root.mainloop()

# def add():
#     result=float(entry1.get())+float(entry2.get())
#     label_result.config(text="Result: "+str(result))
# def minus():
#     result = float(entry1.get()) - float(entry2.get())
#     label_result.config(text="Result: " + str(result))
# def pomnoziti():
#     result = float(entry1.get()) * float(entry2.get())
#     label_result.config(text="Result: " + str(result))
# def podiliti():
#     result = float(entry1.get()) / float(entry2.get())
#     label_result.config(text="Result: " + str(result))
# root=tk.Tk()
# root.title("Камінь ножиці папір")
# root.geometry("500x400")
# entry1=tk.Entry(root, font=("Arial", 14), width=10, justify="center")
# entry1.pack(pady=10)
# entry2=tk.Entry(root, font=("Arial", 14), width=10, justify="center")
# entry2.pack(pady=10)
# button=tk.Button(root, text="Плюс", command=add, font=("Arial", 14))
# button.pack(pady=10)
# button2=tk.Button(root, text="Мінус", command=minus, font=("Arial", 14))
# button2.pack(pady=10)
# button3=tk.Button(root, text="Помножити", command=pomnoziti, font=("Arial", 14))
# button3.pack(pady=10)
# button4=tk.Button(root, text="Поділити", command=podiliti, font=("Arial", 14))
# button4.pack(pady=10)
# label_result=tk.Label(root, text="Результат: ", font=("Arial", 14))
# label_result.pack(pady=10)
# root.mainloop()

def play(user_choice):
    choices = ["Камінь", "Ножиці", "Папір"]
    computer_choice = random.choice(choices)
    if user_choice == computer_choice:
        result = "Нічия!"
    elif (user_choice == "Камінь" and computer_choice == "Ножиці") or \
         (user_choice == "Ножиці" and computer_choice == "Папір") or \
         (user_choice == "Папір" and computer_choice == "Камінь"):
        result = "Ви виграли!"
    else:
        result = "Ви програли!"
    label_result.config(
        text=f"Ваш вибір: {user_choice}\nВибір суперника: {computer_choice}\n{result}"
    )
root = tk.Tk()
root.title("Камінь, ножиці, папір")
root.geometry("400x300")
label_info = tk.Label(root, text="Зробіть свій вибір:", font=("Arial", 14))
label_info.pack(pady=10)
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)
btn_rock = tk.Button(frame_buttons, text="Камінь", font=("Arial", 14),
                     command=lambda: play("Камінь"))
btn_rock.grid(row=0, column=0, padx=10)
btn_scissors = tk.Button(frame_buttons, text="Ножиці", font=("Arial", 14),
                         command=lambda: play("Ножиці"))
btn_scissors.grid(row=0, column=1, padx=10)
btn_paper = tk.Button(frame_buttons, text="Папір", font=("Arial", 14),
                      command=lambda: play("Папір"))
btn_paper.grid(row=0, column=2, padx=10)
label_result = tk.Label(root, text="", font=("Arial", 14))
label_result.pack(pady=20)
root.mainloop()