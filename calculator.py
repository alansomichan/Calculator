import tkinter as tk

window = tk.Tk()
window.title('CALCULATOR')
window.config(bg="black")


def click(event):
    current = display.get()
    text = event.widget.cget('text')

    if text == "=":
        result = eval(current)
        display.delete(0, tk.END)
        display.insert(tk.END, result)
    elif text == "C":
        display.delete(0, tk.END)
    else:
        display.insert(tk.END, text)


display = tk.Entry(window, font=("serif", 25), justify="right")
display.pack(fill=tk.X, padx=10, pady=20, ipady=25)

btn_frame = tk.Frame(window, bg="black")
btn_frame.pack()

button_labels = [
    "7", "8", "9", "+",
    "4", "5", "6", "-",
    "1", "2", "3", "×",
    "C", "0", "/", "=",

]
i = 0
for x in button_labels:
    button = tk.Button(btn_frame, text=x, font=("Gill Sans", 18), padx=25, pady=25, bg="lightblue")
    button.grid(row=i // 4, column=i % 4, sticky="ew", padx=15, pady=15)
    button.bind("<Button-1>", click, )
    i += 1

tk.Label(window, text="CALCULATOR", border=2, background="gray").pack(fill=tk.X)
window.mainloop()
