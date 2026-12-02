import datetime
import time
name = input("Enter your name: ")
presenthour = datetime.datetime.now().hour
if 5<= presenthour < 12:
    print("Good Morning", name)
elif 12 <= presenthour < 17:
    print("Good Afternoon")
else:
    print("Good Evening", name)

responses = {
    "hello": "Hello! How can I assist you today?",
    "goodbye": "Goodbye! Have a great day!",
    "how are you?": "i am fine"
}

def getresponseofbot(userquestion):
    userquestion = userquestion.lower()
    for eachkey in responses:
        if eachkey in userquestion:
            return responses[eachkey]
    else:
        return "I am sorry, I don't understand your question."    
        


while True:
 userinput = input("enter you query ")
 reply = getresponseofbot(userinput)
 print(reply)

 if "bye" in userinput.lower():
    break