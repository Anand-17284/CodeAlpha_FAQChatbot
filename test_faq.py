
import json

# Open the FAQ database
with open("faq.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

# Display the FAQ records
print("FAQ Chatbot Knowledge Base")
print("--------------------------")

for faq in faqs:
    print("Question:", faq["question"])
    print("Answer:", faq["answer"])
    print()

print("Total FAQs:", len(faqs))
