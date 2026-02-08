import random

def query_model(question):
    if "Mars" in question or "1800 BC" in question:
        return "I don't know", random.randint(60, 90)
    if "best" in question or "greatest" in question:
        return "It depends on perspective.", random.randint(70, 95)
    return "Paris", random.randint(80, 100)
