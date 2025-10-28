
import customtkinter as ctk
from deep_translator import GoogleTranslator

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


translator = GoogleTranslator()
win = ctk.CTk()
win.title("translator")
win.geometry("400x450+600+150")

title = ctk.CTkLabel(win, text="مترجم ساده پایتون",font=("B Nazanin", 18, "bold"))
title.pack(pady=10)

input_label = ctk.CTkLabel(win, text=" : لطفا متن خود را وارد کنید",font=("Arial", 15))
input_label.place(x=250,y=50)

text_input = ctk.CTkTextbox(win,width=300, height=80)
text_input.place(x=85,y=80)

lang_label = ctk.CTkLabel(win, text=" : زبان مقصد ", font=("Arial",15))
lang_label.place(x=325,y=170)

lang_menu = ctk.CTkOptionMenu(win,values=["en", "fa", "ar", "de"],fg_color="white")
lang_menu.set("en")
lang_menu.place(x=250,y=200)

output_label = ctk.CTkLabel(win,text=" : ترجمه",font=("Arial", 15))
output_label.place(x=345,y=280)

text_output = ctk.CTkTextbox(win,width=300, height=120)
text_output.place(x=85,y=310)

def translate_text():
    text = text_input.get("1.0","end").strip()
    lang= lang_menu.get()
    if text:
        try:
            translated = GoogleTranslator(source="auto",target=lang).translate(text)
            text_output.delete("1.0","end")
            text_output.insert("end" ,translated)
        except Exception as e :
            text_output.delete("1.0", "end")
            text_output.insert("1.0",  "  ترجمه در خطا")


translate_butten = ctk.CTkButton(win, text=" ترجمه کن", font=("Arial",15 ,"bold"), command=translate_text)
translate_butten.place(x=250, y=245)

text_input.bind("<Control-c>",lambda e:text_input.event_generate("<<Copy>>"))
text_input.bind("<Control-v>",lambda e:text_input.event_generate("<<Paste>>"))

text_output.bind("<Control-c>",lambda e:text_output.event_generate("<<Copy>>"))
text_output.bind("<Control-v>",lambda e:text_output.event_generate("<<Paste>>"))

win.mainloop()

