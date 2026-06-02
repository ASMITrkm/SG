'''Basic Chatbot
 Input user messages.
 Respond with if/elif based on keywords:
o "hello", "help", "bye", "thanks", etc.
 Fallback response if not understood.'''

def chatbot_response(msg):
    msg=msg.lower()
    if 'hello' in msg:
        return "Hello! How can I assist you today?"
    elif 'help' in msg:
        return "Sure! What do you need help with?"
    elif 'bye' in msg:
        return "Goodbye! Have a great day!"
    elif 'thanks' in msg:
        return "You're welcome! Happy to help!"
    else:
        return "I'm sorry, I didn't understand that. Can you please rephrase?"
    
while True:
    user_input=input("You: ")
    if user_input.lower()=='bye':
        print("Chatbot: Goodbye! Have a great day!")
        break
    response=chatbot_response(user_input)
    print("Chatbot:",response)
    
    