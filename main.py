import pyttsx3

import PyPDF2

from tkinter.filedialog import *

book=askopenfilename()
pdfreader=PyPDF2.PdfFileReader(book)
pages=pdfreader.numPages

for num in range(0, pages):
    pages=pdfreader.getPage(num)
    text=pages.extractText()
    player=pyttsx3.init()
    player.say(text)
    player.runAndWait()