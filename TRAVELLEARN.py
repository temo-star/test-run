import tkinter as tk  # Import the Tkinter module

# Create the main application window
root = tk.Tk()

# Set window title
root.title("My Tkinter Window")

# Set window size (width x height)
root.geometry("400x300")
label = tk.Label(root, text="Hello, Tkinter!", font=("Arial", 16))
label.pack(pady=20)  # Add some vertical padding

# Start the Tkinter event loop
root.mainloop()