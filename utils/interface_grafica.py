from tkinter import Tk, Label, Entry, Button, messagebox
from utils.coletar_dados import coletar_dados_amazon
from threading import Thread


def handle_collect():
    loading_label.config(text="Loading... Please wait.")
    window.update()
    Thread(target=run_scraping).start()


def run_scraping():
    product_name = product_entry.get()
    success = coletar_dados_amazon(product_name)

    # Oculta a mensagem de carregamento
    loading_label.config(text="")

    if success:
        messagebox.showinfo("Success", "Data collected and saved successfully!")
    else:
        messagebox.showerror("Error", "Something went wrong while collecting data.")


# GUI setup
window = Tk()
window.title("Web Scraper")
window.geometry("400x180")
window.resizable(False, False)

# Center the window
window.update_idletasks()
width, height = 400, 180
x = (window.winfo_screenwidth() // 2) - (width // 2)
y = (window.winfo_screenheight() // 2) - (height // 2)
window.geometry(f"{width}x{height}+{x}+{y}")

Label(window, text="Enter a product:", font="Arial 13").pack(pady=10)
product_entry = Entry(window, font="Arial 13", width=30)
product_entry.pack(pady=5)
Button(window, text="Collect and Save", command=handle_collect).pack(pady=10)
loading_label = Label(window, text="", font="Arial 10", fg="blue")
loading_label.pack()

window.mainloop()
