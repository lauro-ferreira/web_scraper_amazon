from tkinter import Tk, Label, Entry, Button
from tkinter import messagebox
from utils.coletar_dados import coletar_dados_amazon

def handle_collect():
    product_name = product_entry.get()
    success = coletar_dados_amazon(product_name)
    if success:
        messagebox.showinfo("Success", "Data collected and saved successfully!")
    else:
        messagebox.showerror("Error", "Something went wrong while collecting data.")

window = Tk()
window.title("Web Scraper")
window.geometry("400x150")
window.resizable(False, False)

# Center the window on screen
window.update_idletasks()
width = 400
height = 150
x = (window.winfo_screenwidth() // 2) - (width // 2)
y = (window.winfo_screenheight() // 2) - (height // 2)
window.geometry(f"{width}x{height}+{x}+{y}")

Label(window, text="Enter a product:", font="Arial 13").pack(pady=10)
product_entry = Entry(window, font="Arial 13", width=30)
product_entry.pack(pady=5)
Button(window, text="Collect and Save", command=handle_collect).pack(pady=10)

window.mainloop()
