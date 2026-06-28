print("AI hatbot Started!")
while True:
    user=input("You:").lower()
    name=input("Enter your name:")
    print("savetha",name)
    if user=="hello" or user=="hi":
        print("Bot:Hello!How can i help you?")
    elif user=="how are you":
        print("Bot:I am fine.Thank you!")
        print("Bot:Goodbye!")
        break 
    else:
        print("Bot:Sorry,I dont understand.")