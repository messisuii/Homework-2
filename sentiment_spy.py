import colorama

from colorama import Fore,Style
from textblob import TextBlob

colorama.init()

print(Fore.CYAN + "Welcome to my spybot" + Style.RESET_ALL)

user_name=(Fore.BLACK + "Enter a name:" + Style.RESET_ALL)

if not user_name:
    user_name = print(Fore.RED + "Please enter a name: " + Style.RESET_ALL)

print(Fore.CYAN + user_name + "Tell me something and i will know how you feel")

print(Fore.CYAN + "Type exit if you want to exit chat bot" + Style.RESET_ALL)

while True:
    user_input = input(Fore.BLUE + ">>" + Style.RESET_ALL)
    if not user_input:
        print(Fore.BLUE + "Type in a message" + Style.RESET_ALL)
        continue
    if user_input.lower() == "exit":
        print(Fore.CYAN + "Goodbye" + Style.RESET_ALL)
        break

    blob = TextBlob(user_input)

    sentiment = blob.sentiment.polarity 

    if sentiment > 0:
        print(Fore.GREEN + "Positive" + Style.RESET_ALL)
    elif sentiment < 0:
        print(Fore.RED + "Negative" + Style.RESET_ALL)
    else:
        print(Fore.YELLOW + "Neutral" + Style.RESET_ALL)
