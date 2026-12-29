import pandas as pd
import datetime as dt
import random
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

my_email = os.environ.get('MY_EMAIL')
print(my_email)
app_password = os.environ.get("APP_PASSWORD")

def update_birthday_csv():
    birthday_dict = {
        'name':['Ramila','Gautam'],
        'email':['gautammali740@gmail.com','gautammali740@gmail.com'],
        'year':[2002,2000],
        'month':[9,12],
        'day':[20,29]
    }
    df = pd.DataFrame(birthday_dict)
    df.to_csv('birthdays.csv',index=False)

def send_a_birthday_wish():
    birthday_df = pd.read_csv("birthdays.csv")
    now = dt.date.today()
    for index,bd in birthday_df.iterrows():
        if bd['month'] == now.month and bd['day'] == now.day:
            letter_path = f"./letter_templates/letter_{random.randint(1, 3)}.txt"
            with open(letter_path) as letter_file:
                birthday_letter = letter_file.read()
                birthday_letter = birthday_letter.replace('[NAME]',bd['name'])
                send_email(bd['email'],birthday_letter)


def send_email(email:str,birthday_letter:str):
    print("sending wishes")
    with smtplib.SMTP('smtp.gmail.com',587) as connection:
        connection.starttls()
        connection.login(my_email,app_password)
        connection.sendmail(from_addr=my_email,to_addrs=email,msg=birthday_letter)
        print("wished send successfully")

send_a_birthday_wish()
