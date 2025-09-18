##bmı kilonun(kilo), boyun(metre) karesine bölünmesiyle bulunurmuş
from tkinter import *
from warnings import catch_warnings

root=Tk()
root.geometry("300x300")
root.title("BMI Calculator")


labelkilo = Label(text="Kilo")
labelkilo.grid(row=0, column=0, padx=10, pady=10)
kilo = Entry(width=35)
kilo.grid(row=0, column=1, padx=10, pady=10)

labelboy = Label(text="Boy")
labelboy.grid(row=1, column=0, padx=10, pady=10)
boy = Entry(width=35)
boy.grid(row=1, column=1, padx=10, pady=10)
label_result = Label(text="", font=("Arial", 12), fg="blue")
label_result.grid(row=3, column=0, columnspan=2, pady=10)

def calculate_bmi():
    try:
        index = float(kilo.get()) / (float(boy.get()) * float(boy.get()))

        if index < 18.5:
            sonuc = "Zayıf"
        elif 18.5 <= index < 25:
            sonuc = "Normal"
        elif 25 <= index < 30:
            sonuc = "Kilolu"
        elif 30 <= index < 35:
            sonuc = "Obez"
        elif 35 <= index:
            sonuc = "Morbid Obez"
        else:
            sonuc = "Geçersiz"

        label_result.config(text=f"BMI: {index:.2f} → {sonuc}")

    except ValueError:
        label_result.config(text="Lütfen sayısal değer giriniz")
        print(Label(text="Eksik değer"))
button_calculate=Button(root,text="Calculate",fg="red",command=calculate_bmi)
button_calculate.grid(row=2,column=0,padx=10,pady=10)



mainloop()
