import tkinter as tk

def calculate_product():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        product = num1 * num2
        
        result_box.delete(1.0, tk.END)
        result_box.insert(tk.END, f"Product: {product}")
    except ValueError:
        result_box.delete(1.0, tk.END)
        result_box.insert(tk.END, "Please enter valid numbers.")

root = tk.Tk()
root.geometry("400x300")
root.title("Getting Started with Widgets")
root.configure(bg="#f0f4f8")

desc_label = tk.Label(
    root, 
    text="Enter two numbers below to calculate their product.", 
    bg="#2b5876", 
    fg="white", 
    font=("Arial", 10, "bold"),
    pady=5
)
desc_label.pack(fill=tk.X, pady=(0, 10))

label1 = tk.Label(root, text="Enter first number:", bg="#f0f4f8", fg="#333333")
label1.pack()

entry1 = tk.Entry(root, width=25, bg="white", fg="black")
entry1.pack(pady=(2, 10))

label2 = tk.Label(root, text="Enter second number:", bg="#f0f4f8", fg="#333333")
label2.pack()

entry2 = tk.Entry(root, width=25, bg="white", fg="black")
entry2.pack(pady=(2, 15))

calc_button = tk.Button(
    root, 
    text="Calculate Product", 
    command=calculate_product, 
    bg="#4e89ae", 
    fg="white",
    font=("Arial", 10, "bold")
)
calc_button.pack(pady=(0, 15))

result_box = tk.Text(root, height=2, width=30, bg="#e2e8f0", fg="#1a202c")
result_box.pack()

root.mainloop()
