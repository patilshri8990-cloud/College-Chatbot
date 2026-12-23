
print("================================")
print("       COLLEGE CHATBOT")
print("================================")

name = input("Enter your name: ")

print("\nHello", name, "!")
print("Welcome to our College Assistant.")

print("\nYou can ask me about:")
print("1. Admission")
print("2. Fees")
print("3. Courses")
print("4. Library")
print("5. Exit")

while True:
    question = input("\nAsk your question: ").lower()

    if "admission" in question:
        print("Chatbot: Please contact the admission department for admission details.")

    elif "fees" in question:
        print("Chatbot: Please contact the college office for fee information.")

    elif "courses" in question:
        print("Chatbot: Our college offers different undergraduate and postgraduate courses.")

    elif "library" in question:
        print("Chatbot: The college library provides books and study materials.")

    elif "exit" in question:
        print("Chatbot: Thank you for using our College Assistant!")
        break

    else:
        print("Chatbot: Sorry, I don't know the answer yet.")
