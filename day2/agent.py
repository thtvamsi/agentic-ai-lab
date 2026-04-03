import tools

user_input = input("Enter command: ").lower()

# Decision logic
if "calculate" in user_input:
    expression = user_input.replace("calculate", "")
    result = tools.calculator(expression)
    print(result)

elif "weather" in user_input:
    city = "Hyderabad"  # default city
    result = tools.weather(city)
    print(result)

elif "summarize" in user_input:
    text = user_input.replace("summarize", "")
    result = tools.summarize(text)
    print(result)

else:
    print("I don't understand")