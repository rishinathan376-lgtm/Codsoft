import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt


bmi_records = []  
def calculate_bmi():
    name = entry_name.get().strip()
    try:
        weight = float(entry_weight.get())
        height = float(entry_height.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter numeric values for weight and height.")
        return

    if not name:
        messagebox.showerror("Missing Name", "Please enter your name.")
        return

    if height <= 0 or weight <= 0:
        messagebox.showerror("Invalid Input", "Weight and height must be positive numbers.")
        return

    bmi = round(weight / (height ** 2), 2)
    category = classify_bmi(bmi)

    
    user_data = {"name": name, "weight": weight, "height": height, "bmi": bmi, "category": category}
    bmi_records.append(user_data)

    
    label_result.config(text=f"{name}'s BMI: {bmi} ({category})", fg="blue")

    
    entry_name.delete(0, tk.END)
    entry_weight.delete(0, tk.END)
    entry_height.delete(0, tk.END)



def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"



def show_all_users():
    if not bmi_records:
        messagebox.showinfo("No Data", "No BMI records available.")
        return

    records_text = "---- All BMI Records ----\n"
    for record in bmi_records:
        records_text += f"{record['name']}: BMI={record['bmi']} ({record['category']})\n"

    messagebox.showinfo("BMI Records", records_text)



def visualize_bmi():
    if not bmi_records:
        messagebox.showinfo("No Data", "No BMI data to visualize.")
        return

    names = [record['name'] for record in bmi_records]
    bmis = [record['bmi'] for record in bmi_records]

    plt.bar(names, bmis)
    plt.title("BMI Comparison of Users")
    plt.xlabel("User Name")
    plt.ylabel("BMI Value")
    plt.grid(True)
    plt.show()



root = tk.Tk()
root.title("Smart BMI Analyzer")
root.geometry("400x400")
root.config(bg="#f0f8ff")

title_label = tk.Label(root, text="Smart BMI Analyzer", font=("Arial", 18, "bold"), bg="#f0f8ff", fg="darkblue")
title_label.pack(pady=10)


tk.Label(root, text="Enter Name:", bg="#f0f8ff").pack()
entry_name = tk.Entry(root, width=30)
entry_name.pack(pady=5)


tk.Label(root, text="Enter Weight (kg):", bg="#f0f8ff").pack()
entry_weight = tk.Entry(root, width=30)
entry_weight.pack(pady=5)


tk.Label(root, text="Enter Height (m):", bg="#f0f8ff").pack()
entry_height = tk.Entry(root, width=30)
entry_height.pack(pady=5)


tk.Button(root, text="Calculate BMI", command=calculate_bmi, bg="lightgreen").pack(pady=10)
tk.Button(root, text="Show All Records", command=show_all_users, bg="lightblue").pack(pady=5)
tk.Button(root, text="Visualize BMI Graph", command=visualize_bmi, bg="lightyellow").pack(pady=5)


label_result = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f0f8ff")
label_result.pack(pady=15)


root.mainloop()