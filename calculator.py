from tkinter import Tk, Entry, StringVar, Button
from operations import clear_varstring, press, equalpress

root = Tk()

root.configure(background="#333333")
root.title("Calculator")
root.geometry("386x168")

equation = StringVar()
expression_entry = Entry(root, textvariable=equation).grid(
    row=0, columnspan=4, sticky="nsew"
)

btn7 = Button(
    root, text=" 7 ", fg="#fff", bg="#999", command=lambda: press(equation, 7)
).grid(row=1, column=0, sticky="nsew")
btn8 = Button(
    root, text=" 8 ", fg="#fff", bg="#999", command=lambda: press(equation, 8)
).grid(row=1, column=1, sticky="nsew")
btn9 = Button(
    root, text=" 9 ", fg="#fff", bg="#999", command=lambda: press(equation, 9)
).grid(row=1, column=2, sticky="nsew")

btn4 = Button(
    root, text=" 4 ", fg="#fff", bg="#999", command=lambda: press(equation, 4)
).grid(row=2, column=0, sticky="nsew")
btn5 = Button(
    root, text=" 5 ", fg="#fff", bg="#999", command=lambda: press(equation, 5)
).grid(row=2, column=1, sticky="nsew")
btn6 = Button(
    root, text=" 6 ", fg="#fff", bg="#999", command=lambda: press(equation, 6)
).grid(row=2, column=2, sticky="nsew")

btn1 = Button(
    root, text=" 1 ", fg="#fff", bg="#999", command=lambda: press(equation, 1)
).grid(row=3, column=0, sticky="nsew")
btn2 = Button(
    root, text=" 2 ", fg="#fff", bg="#999", command=lambda: press(equation, 2)
).grid(row=3, column=1, sticky="nsew")
btn3 = Button(
    root, text=" 3 ", fg="#fff", bg="#999", command=lambda: press(equation, 3)
).grid(row=3, column=2, sticky="nsew")

btn0 = Button(
    root, text=" 0 ", fg="#fff", bg="#999", command=lambda: press(equation, 0)
).grid(row=4, column=1, sticky="nsew")
decimal = Button(
    root, text=" . ", fg="#fff", bg="#999", command=lambda: press(equation, ".")
).grid(row=4, column=2, sticky="nsew")

plus = Button(
    root, text=" + ", fg="#fff", bg="#fe9727", command=lambda: press(equation, "+")
).grid(row=1, column=3, sticky="nsew")
minus = Button(
    root, text=" - ", fg="#fff", bg="#fe9727", command=lambda: press(equation, "-")
).grid(row=2, column=3, sticky="nsew")
multiply = Button(
    root, text=" * ", fg="#fff", bg="#fe9727", command=lambda: press(equation, "*")
).grid(row=3, column=3, sticky="nsew")
divide = Button(
    root, text=" / ", fg="#fff", bg="#fe9727", command=lambda: press(equation, "/")
).grid(row=4, column=3, sticky="nsew")

equal = Button(
    root, text=" = ", fg="#fff", bg="#fe9727", command=lambda: equalpress(equation)
).grid(row=4, column=0, sticky="nsew")
clear = Button(
    root,
    text=" Clear ",
    fg="#fff",
    bg="#888",
    command=lambda: clear_varstring(equation),
).grid(row=5, column=2, columnspan=2, sticky="nsew")
exit_btn = Button(root, text="Exit", command=root.quit, fg="#fff", bg="#999").grid(
    row=5, column=0, columnspan=2, sticky="nsew"
)

root.mainloop()
