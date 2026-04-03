import datetime

def calculate(text):
    try:
        expression = text.replace("calculate", "")
        return eval(expression)
    except:
        return "Invalid calculation"

def get_date():
    return datetime.datetime.now()

def greet():
    return "Hello! How can I help you?"

# Main agent loop
user_input = input("Enter command: ").lower()

if "calculate" in user_input:
    print(calculate(user_input))

elif "date" in user_input:
    print(get_date())

elif "hello" in user_input:
    print(greet())

else:
    print("I don't understand")