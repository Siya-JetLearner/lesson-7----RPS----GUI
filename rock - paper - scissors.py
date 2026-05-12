from tkinter import *
import tkinter.font as font
import random


player_score = 0
computer_score = 0


options = [('rock', 0), ('paper', 1), ('scissors', 2)]




def computer_wins():
    global computer_score, player_score
    computer_score += 1
    winner_label.config(text="Computer Won!!!")
    update_score()

def player_wins():
    global computer_score, player_score
    player_score += 1
    winner_label.config(text="Player Won!!!")
    update_score()

def tie():
    winner_label.config(text="TIE!!!")
    update_score()

def update_score():
    computer_score_label.config(text="Computer Score : " + str(computer_score))
    player_score_label.config(text="Player Score : " + str(player_score))

def get_computer_choice():
    return random.choice(options)

def player_choice(player_input):
    global player_score, computer_score

    computer_input = get_computer_choice()



    player_choice_label.config(text="Your Selected : " + player_input[0])
    computer_choice_label.config(text="Computer Selected : " + computer_input[0])

 

    if player_input[1] == computer_input[1]:
        tie()
    elif (player_input[1] == 0 and computer_input[1] == 2) or \
         (player_input[1] == 1 and computer_input[1] == 0) or \
         (player_input[1] == 2 and computer_input[1] == 1):
        player_wins()
    else:
        computer_wins()






game_window = Tk()
game_window.title("Rock Paper Scissors Game")
game_window.geometry("500x300")
game_window.config(bg="#f8c7b3")



app_font = font.Font(size=12)




game_title = Label(game_window, text='Rock Paper Scissors',
                   font=font.Font(size=20), fg='black', bg="#b9e2a0")
game_title.pack()


winner_label = Label(game_window, text="Let's Start the Game...",
                     fg='blue', font=font.Font(size=13), pady=8, bg="#b9e2a0")
winner_label.pack()


input_frame = Frame(game_window, bg="#f8c7b3")
input_frame.pack()





player_options = Label(input_frame, text="Your Options : ",
                       font=app_font, fg='black', bg="#a2c1e2")
player_options.grid(row=0, column=0, pady=8)


score_label = Label(input_frame,text="Score : ",font=app_font,fg='black',bg="#a2c1e2")
score_label.grid(row=2, column=0, pady=8)






rock_btn = Button(input_frame, text='Rock', width=15, bd=0,
                  bg='pink', pady=5,
                  command=lambda: player_choice(options[0]))
rock_btn.grid(row=1, column=1, padx=8, pady=5)

paper_btn = Button(input_frame, text='Paper', width=15, bd=0,
                   bg='silver', pady=5,
                   command=lambda: player_choice(options[1]))
paper_btn.grid(row=1, column=2, padx=8, pady=5)

scissors_btn = Button(input_frame, text='Scissors', width=15, bd=0,
                      bg='lightblue', pady=5,
                      command=lambda: player_choice(options[2]))
scissors_btn.grid(row=1, column=3, padx=8, pady=5)







result_frame = Frame(game_window, bg="#f2c6c2")
result_frame.pack(pady=10)

player_choice_label = Label(result_frame, text="Your Selected : ",
                            font=app_font, bg="#cc5b8c")
player_choice_label.grid(row=0, column=0, padx=10)

player_score_label = Label(result_frame, text="Player Score : 0",
                           font=app_font, bg="#cc5b8c")
player_score_label.grid(row=0, column=1, padx=10)

computer_choice_label = Label(result_frame, text="Computer Selected : ",
                              font=app_font, bg="#cc5b8c")
computer_choice_label.grid(row=1, column=0, padx=10)

computer_score_label = Label(result_frame, text="Computer Score : 0",
                             font=app_font, bg="#cc5b8c")
computer_score_label.grid(row=1, column=1, padx=10)





game_window.mainloop()