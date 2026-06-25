from voice_module.speak import speak_list
import datetime

from email_module.email_reader import check_email


def greet_user(name):

    hour = datetime.datetime.now().hour

    if hour < 12:
        return "Good morning " + name

    elif hour < 18:
        return "Good afternoon " + name

    else:
        return "Good evening " + name


def show_information(name):

    print("DEBUG show_information start")

    lines = [
        greet_user(name),
        "Here is your information"
    ]

    speak_list(lines)

    print("DEBUG calling email")

    check_email()

    print("DEBUG show_information end")


def unknown_person():

    print("DEBUG unknown")

    speak_list([
        "I do not know you",
        "Please tell who you are"
    ])