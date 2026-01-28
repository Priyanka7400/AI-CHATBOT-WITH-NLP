import nltk
from nltk.tokenize import word_tokenize

print("Hello! I am a simple chatbot.")
print("Ask me something about Python (type 'exit' to quit).")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Bot: Goodbye!")
        break

    elif "python" in user_input:
        print("Bot: Python is a popular programming language used for web, AI, data science, and more.")

    elif "loop" in user_input:
        print("Bot: A loop lets you run code multiple times. Common loops are for and while.")

    elif "variable" in user_input:
        print("Bot: Variables store data values, like numbers or text.")

    elif "computer" in user_input:
  print("A computer is an electronic device that manipulates information,or data.")

    else:
        print("Bot: Sorry, I don't understand that yet.")
