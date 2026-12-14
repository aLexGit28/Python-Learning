from tkinter import * # type: ignore

root = Tk()
root.title("BMI Manager")
root.geometry("400x450")

def calculate_bmi():
    h = height.get()
    w = weight.get()

    # Convert height into meters
    if height_unit.get() == "cm":
        h = h / 100

    # Convert weight into kilograms
    if weight_unit.get() == "lbs":
        w = w * 0.453592

    bmi = w / (h ** 2)

    result.config(text=f"Your BMI: {bmi:.2f}")


Label(root, text="BMI Calculator",
      font=("Arial", 20)).pack()

# Height input
Label(root, text="Select Height").pack()

height_unit = StringVar(value="m")

OptionMenu(root, height_unit, "m", "cm").pack()

height = Scale(root, from_=0.5, to=2.5,
               resolution=0.01,
               orient=HORIZONTAL, length=300)
height.set(1.70)
height.pack()


# Change height scale according to unit
def change_height(*args):
    if height_unit.get() == "cm":
        height.config(from_=50, to=250, resolution=1)
        height.set(170)
    else:
        height.config(from_=0.5, to=2.5, resolution=0.01)
        height.set(1.70)

height_unit.trace_add("write", change_height)


# Weight input
Label(root, text="Select Weight").pack()

weight_unit = StringVar(value="kg")

OptionMenu(root, weight_unit, "kg", "lbs").pack()

weight = Scale(root, from_=10, to=250,
               orient=HORIZONTAL, length=300)
weight.set(65)
weight.pack()


# Calculate button
Button(root, text="Calculate BMI",
       command=calculate_bmi).pack(pady=15)

# Display result
result = Label(root, text="Your BMI Result",
               font=("Arial", 16))
result.pack()

root.mainloop()