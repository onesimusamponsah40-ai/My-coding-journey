import tkinter as tk

window = tk.Tk()
window.title("TO-DO list app")
window.geometry("500x600")
window.config(bg="white")


def add_item():
    item = user_entry.get()
    if item:
        list_listbox.insert(tk.END,item)
        user_entry.delete(0,tk.END)
def remove_item():
    pick = list_listbox.curselection()
    if pick:
        list_listbox.delete(pick[0])
def clear_list():
    list_listbox.delete(0,tk.END)
def save_list():
    with open("tasks.txt", "w") as f:
        for task in list_listbox.get(0, tk.END):
            f.write(task + "\n")


app_label = tk.Label(window, text="TO-DO List",background="blue")
app_label.pack(side="top",anchor="w")
list_listbox = tk.Listbox(window,background="lightgray",highlightbackground="purple",highlightthickness=3,width=50,height=20,fg="black")
list_listbox.pack(padx=(10,10))
user_entry = tk.Entry(window, width=30)
user_entry.pack(pady=(20, 20))
add_button = tk.Button(window, text="ADD",command=add_item)
add_button.pack(pady=(20,20))
Remove_button = tk.Button(window,text="REMOVE",command=remove_item)
Remove_button.pack(pady=(20,20))
clear_button = tk.Button(window,text="CLEAR",command=clear_list)
clear_button.pack(pady=20)
save__button = tk.Button(window,text="SAVE",command=save_list)
save__button.pack(pady=20)


    
window.mainloop()

