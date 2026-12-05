from googletrans import Translator

from gtts import gTTS

tem=Translator()

t=input("enter text here:")
con=input("select convert language(te/en/hi/ta):")

# t="my name is bhavani.i completed my btech at mina institute.currently i am persuing python fullstack course at 10000 coders  "

convert=tem.translate(text=t,dest=con)

# print(convert.text)

s=gTTS(text=convert.text)

s.save("gtts100.mp3")




#link to qr
import qrcode

qr=qrcode.make("")

qr.save("zoom1.jpg")



#text to qrcode
import qrcode

emp_id=['ajay101','sai102','kumar103']

for x in emp_id:
    qr=qrcode.make(x)
    qr.save(f"{x}.png")







