import  tkinter as tk


root=tk.Tk()
root.title("My First GUI")  
root.geometry("400x300")
label=tk.Label(root,text="Hello, World!",font=("Arial", 16))
label.pack(pady=20)
button=tk.Button(root,text="Click Me",font=("Arial", 14),command=lambda: label.config(text="Button Clicked!"))
button.pack(pady=10)

tk.Button(root, text="Exit", font=("Arial", 14), command=root.destroy).pack(pady=10)
tk.Label(root, text="This is a simple GUI application.", font=("Arial", 12)).pack(pady=10)





root.mainloop()