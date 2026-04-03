import tools

# 🔹 Decision function (LLM simulation)
def decide_tool(query):
    query = query.lower()

    if "calculate" in query or any(op in query for op in ["+", "-", "*", "/"]):
        return "calculator"

    elif "weather" in query:
        return "weather"

    elif "summarize" in query or len(query.split()) > 10:
        return "summarizer"

    else:
        return "unknown"


# 🔹 Main program
user_input = input("Enter command: ")

tool = decide_tool(user_input)

if tool == "calculator":
    expression = user_input.replace("calculate", "")
    result = tools.calculator(expression)

elif tool == "weather":
    result = tools.weather("Hyderabad")

elif tool == "summarizer":
    text = user_input.replace("summarize", "")
    result = tools.summarize(text)

else:
    result = "I don't understand"

# 🔹 Logs
print("INPUT:", user_input)
print("SELECTED TOOL:", tool)
print("OUTPUT:", result)