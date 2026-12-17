import customtkinter as ctk
from CTkCodeBoxPlus import *

class CodeBox(ctk.CTkFrame):
    def __init__(self, root):
        codebox = CTkCodeBox(root, language="python")
        codebox.pack(padx=10, pady=10, expand=True,fill="both")


if __name__ == "__main__":
    subapp = ctk.CTk()
    subapp.title("Cobaltide gui: code")
    CodeBox(subapp)
    subapp.mainloop()