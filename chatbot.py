print("            WELCOME TO CHATBOT        ")
print("I am your virtual assistant, how can I help you today?")
print("======================================")
print("Type 'exit' to end the conversation.")
print("===================================")

while True:
    input_text = input("You: ").strip().lower()

    if input_text == 'exit':
        print("Chatbot: Goodbye! Have a great day!")
        break
    elif input_text in ('hi', 'hello', 'hey'):
        print("Chatbot: Hello! How can I help you?")
    elif 'how are you' in input_text:
        print("Chatbot: I'm doing great, thanks for asking!")
    elif input_text == '':
        print("Chatbot: Please type something.")
    else:
        print("Chatbot: Sorry, I didn't understand that. Can you rephrase?")
