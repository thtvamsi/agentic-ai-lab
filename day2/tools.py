import datetime

# Tool 1: Calculator
def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Invalid calculation"

# Tool 2: Weather (mock)
def weather(city):
    return f"The weather in {city} is sunny (mock data)"

# Tool 3: Summarizer
def summarize(text):
    if len(text) <= 50:
        return text
    return text[:50] + "..."