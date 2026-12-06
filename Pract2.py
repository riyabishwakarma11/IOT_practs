
import tkinter as tk
import winsound

# Create the main window
root = tk.Tk()
root.title("IoT Practical - Mouse Hover")
root.geometry("400x300")

# Function to change color and play beep
def on_hover(event):
    pane.config(bg="lightgreen")
    winsound.Beep(1000, 300)

# Function to restore original color
def on_leave(event):
    pane.config(bg="lightblue")

# Create a pane
pane = tk.Frame(root, bg="lightblue", width=300, height=150)
pane.pack(pady=60)

# Bind mouse events
pane.bind("<Enter>", on_hover)
pane.bind("<Leave>", on_leave)

# Run the application
root.mainloop()
