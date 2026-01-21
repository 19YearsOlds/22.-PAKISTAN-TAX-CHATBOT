from transformers import pipeline

qa_pipeline = pipeline("text-generation", model="llama3_pakistan_tax")

while True:
    user_input = input("Ask your tax question: ")
    if user_input.lower() == "exit":
        break
    response = qa_pipeline(user_input)
    print("Chatbot:", response[0]['generated_text'])