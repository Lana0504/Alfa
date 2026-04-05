from tkinter import*
import requests
from bs4 import BeautifulSoup
#response = requests.get("https://www.google.com")
#print(response.status_code)

def  get_pogoda():
    req=requests.get("https://sinoptik.ua/pohoda/vilnohirsk")
    soup=BeautifulSoup(req.content,"html.parser")
    pogoda=soup.find("p",class_="R1ENpvZz")
    print(pogoda.text)
    temp.config(text=pogoda.text)
    
root=Tk()
root.geometry("500x500")
root.title("Погода Вільногірськ")
title=Label(root, text="Вільногірськ",font="Calibri 30")
title.pack(pady=20)
temp=Label(root, text="0", font="Consolas 100")
temp.pack(pady=8)
get_pogoda()
update=Button(root,text="Оновити", font="Arial 30",command=get_pogoda)
update.pack()
root.mainloop()
