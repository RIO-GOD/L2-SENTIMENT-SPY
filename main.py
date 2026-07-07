from textblob import TextBlob
from colorama import Fore, Style
import colorama

colorama.init() 

print (f"{Fore.RED}Welcome to sentiment spy{Style.RESET_ALL}")
name=input(f"{Fore.MAGENTA}Enter your name: {Style.RESET_ALL}")
print("HELLO",name)

while True:
 text=input("Enter the sentence to analyse:").strip()
 if text=="Exit":
  print("GOODBYE, Hope to see you later")
  break
 polarity=TextBlob(text).sentiment.polarity
 if polarity > 0.25:
  print(" Positive sentence detected")
 elif polarity < -0.25:
  print(" Negetive sentence detected")
 else:
  print("Neutral sentence detected")
