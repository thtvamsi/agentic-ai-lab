import datetime

def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Invalid calculation"

def weather(city):
    return f"Weather in {city} is sunny (mock)"

def summarize(text):
    if len(text) <= 50:
        return text
    return text[:50] + "..."