from tkinter import *
import random

app = Tk()
app.title('Tic-Tac-Toe')

num_list = [1,2,3,4,5,6,7,8,9]
num_list_judgement = []
num_list2_judgement = []
victory = ""
end = 0

def AI(num_list, num_list_judgement, num_list2_judgement):
    def is_list_included(list1, list2):
        return all(item in list2 for item in list1)

    def conversion(my_list):
        return my_list[0] if my_list else None

    def Element_Output(answer, answer2):
        return [element for element in answer2 if element not in answer]

    element = [[1,2],[2,1],[2,3],[3,2],[1,3],[3,1],[4,5],[5,4],[5,6],[6,5],[4,6],[6,4],
               [7,8],[8,7],[8,9],[9,8],[7,9],[9,7],[1,5],[5,1],[5,9],[9,5],[1,9],[9,1],
               [3,5],[5,3],[5,7],[7,5],[3,7],[7,3],[1,4],[4,1],[4,7],[7,4],[1,7],[7,1],
               [2,5],[5,2],[5,8],[8,5],[3,6],[6,3],[6,9],[9,6],[3,9],[9,3]]

    order = [0,0,0,0,0,0,1,1,1,1,1,1,2,2,2,2,2,2,
             3,3,3,3,3,3,4,4,4,4,4,4,
             5,5,5,5,5,5,6,6,6,6,6,6,
             7,7,7,7,7,7]

    Original_list = [[1,2,3],[4,5,6],[7,8,9],[1,5,9],
                     [3,5,7],[1,4,7],[2,5,8],[3,6,9]]

    answer = None
    Can_t_place = 0
    for i in range(len(element)):
        answer_Borrow = Element_Output(element[i], Original_list[order[i]])
        answer_Borrow = conversion(answer_Borrow)

        if answer_Borrow is None:
            continue

        if is_list_included(element[i], num_list2_judgement) and answer_Borrow in num_list:
            return answer_Borrow

    for i in range(len(element)):
        answer_Borrow = Element_Output(element[i], Original_list[order[i]])
        answer_Borrow = conversion(answer_Borrow)

        if answer_Borrow is None:
            continue

        if is_list_included(element[i], num_list_judgement) and answer_Borrow in num_list:
            return answer_Borrow

    return random.choice(num_list) if num_list else None



patterns = [
    [1,2,3],[4,5,6],[7,8,9],
    [1,5,9],[3,5,7],
    [1,4,7],[2,5,8],[3,6,9]
]

def check():
    global end

    for p in patterns:
        if all(i in num_list_judgement for i in p):
            label1.config(text="You win!")
            end = 1
            return
        if all(i in num_list2_judgement for i in p):
            label1.config(text="You lose!")
            end = 1
            return

    if not num_list:
        label1.config(text="draw!")
        end = 1


def click(n):
    global end

    if n not in num_list or end:
        return

   
    num_list.remove(n)
    num_list_judgement.append(n)
    buttons[n-1].config(text="〇")

    check()
    if end:
        return

 
    ai = AI(num_list, num_list_judgement, num_list2_judgement)
    if ai:
        num_list.remove(ai)
        num_list2_judgement.append(ai)
        buttons[ai-1].config(text="✕")

    check()


# ===== UI =====
label1 = Label(app, text="you", font=("Arial", 20))
label1.grid(row=0, column=0, columnspan=3)

buttons = []
for i in range(9):
    btn = Button(app, text="?", width=5, height=2,
                 font=("Arial", 30),
                 command=lambda i=i: click(i+1))
    btn.grid(row=1 + i//3, column=i%3)
    buttons.append(btn)

app.mainloop()
