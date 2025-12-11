import yagmail
import pandas as pd
import datetime
import time

from Email_with_oop_write.config import ADMIN_EMAIL_PASSWORD, TARGET_HOUR, TARGET_MINUTE
from Email_with_oop_write.news import NewsFeed



def should_to(now, sent_today):
        if not sent_today:
                if now.hour > TARGET_HOUR or (now.hour == TARGET_HOUR and now.minute >= TARGET_MINUTE):
                        return True
                return False
def reset_daily_flag(now, sent_today):
        if now.hour == 0 and now.minute == 0:
                return False
        return sent_today
def send_daily_news():
    df = pd.read_excel("people.xlsx")

    for index, row in df.iterrows():
            # print(row, "\n")
            # print(row["interest"], "\n")

            today = datetime.date.today().isoformat()
            yesterday = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
            user_interest = row["interest"]
            user_language = row.get("language", "en")
            # print(today)
            # print(yesterday)  
            news_feed = NewsFeed(
                interests=user_interest,
                from_date=yesterday,
                to_date=today,
                language=user_language


            )

            email_body = news_feed.get_news()
            mail_contects = f"Hi {row['name']}\n\n See what's on about {user_interest} today!\n\n {email_body}"

            email = yagmail.SMTP(
                user="1998ivankaa@gmail.com", password=ADMIN_EMAIL_PASSWORD
            )
            email.send(
                to=row["email"],
                subject=f"Your {user_interest} news are ahead for today!",
                contents=mail_contects,
            )
            


if __name__ == "__main__":
    sent_today = False
    while True:
        now = datetime.datetime.now()
        sent_today = reset_daily_flag(now, sent_today)

        if should_to(now, sent_today):
            send_daily_news()
            sent_today = True
        time.sleep(30)