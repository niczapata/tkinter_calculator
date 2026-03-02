def press(equation, num):
    equation.set(equation.get() + str(num))


def equalpress(equation):
    try:
        total = str(eval(equation.get()))
        equation.set(total)
    except:
        equation.set("Error")


def clear_varstring(equation):
    equation.set("")
