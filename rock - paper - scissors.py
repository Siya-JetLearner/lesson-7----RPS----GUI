from tkinter import *
import tkinter.font as font
import random

game_window = Tk()
game_window.title("Rock Paper Scissors Game")
game_window.geometry("500x300")
game_window.config(bg="#f49d95")


options = [('rock', 0), ('paper', 1), ('scissors', 2)]

app_font = font.Font(size=12)

game_title = Label(game_window, text='Rock Paper Scissors',
                   font=font.Font(size=25), fg='black', bg="#c6f9ff")

game_title.pack()



winner_label = Label(game_window, text="Let's Start the Game...",
                     fg='green', font=font.Font(size=13), pady=16 , bg="#f49d95")
winner_label.pack()


input_frame = Frame(game_window , bg="#f9d9c8")
input_frame.pack()


player_options = Label(input_frame, text="Your Options : ",
                       font=app_font, fg='black', bg="#f9d9c8")
player_options.grid(row=0, column=0, pady=4)


rock_btn = Button(input_frame, text='Rock', width=10, bd=0,
                  bg='pink', pady=5,
                  command=lambda: player_choice(options[0]))
rock_btn.grid(row=1, column=1, padx=6, pady=4)


paper_btn = Button(input_frame, text='Paper', width=10, bd=0,
                   bg='silver', pady=5,
                   command=lambda: player_choice(options[1]))
paper_btn.grid(row=1, column=2, padx=4, pady=4)


scissors_btn = Button(input_frame, text='Scissors', width=10, bd=0,
                      bg='lightblue', pady=5,
                      command=lambda: player_choice(options[2]))
scissors_btn.grid(row=1, column=3, padx=4, pady=4)


result_frame = Frame(game_window, bg="#c3f1eb")
result_frame.pack(pady=10)



player_choice = Label(result_frame, text="Your Selected : ",
                            font=app_font, bg="#fffad9")
player_choice.grid(row=0, column=0, padx=6)

player_score_label = Label(result_frame, text="Player Score : 0",
                           font=app_font, bg="#fffad9")
player_score_label.grid(row=0, column=1, padx=6)

computer_choice_label = Label(result_frame, text="Computer Selected : ",
                              font=app_font, bg="#fffad9")
computer_choice_label.grid(row=1, column=0, padx=6)

computer_score_label = Label(result_frame, text="Computer Score : 0",
                             font=app_font, bg="#fffad9")
computer_score_label.grid(row=1, column=1, padx=6)

game_window.mainloop()