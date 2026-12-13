import requests:
 import quote 
print("Hello my name is JAMAL.")
print("Ask the AI anything")

while True:
    question = input("you:")
    if questiom.lower() == "quit":
        break

    response = requests.get("https://text.pollinatioms.ai/) + quote(question)
