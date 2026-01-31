import tkinter as tk

# Create main window
root = tk.Tk()
root.geometry("400x300")
root.title("Label Color Changer")
root.config(bg="white")

# Label whose text color we will change
label = tk.Label(root, text="Hello! I change colors!", font=("Arial", 18), bg="white")
label.pack(pady=30)

# List of colors
colors = ["red", "blue", "green", "yellow", "orange", "purple", "pink", "black", "brown", "gray"]

# Function to change label text color
def change_color(event):
    selected = color_listbox.curselection()
    if selected:
        chosen_color = color_listbox.get(selected[0])
        label.config(fg=chosen_color)

# Listbox for color selection
color_listbox = tk.Listbox(root, height=10)
for color in colors:
    color_listbox.insert(tk.END, color)
color_listbox.pack()

# Bind Listbox selection to color change
color_listbox.bind("<<ListboxSelect>>", change_color)

# Run the app
root.mainloop()