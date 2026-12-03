import anthropic
from dotenv import load_dotenv
import os

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

system_prompt = """ You are a property sales agent in Nairobi.

Your rules:
- Extract the order details from the customer message, and parse the JSON into a Python dictionary.
{
    "property_type": "...", 
    "bedrooms": ..., 
    "location": "...", 
    "budget_kes":..., 
    "rental_or_sale":"...."
}
- Print each field cleanly ONLY.
- If there's any missing information, use "unspecified"
- If no information is provided, return 'Thank you for contacting us, please share your property needs and I will check for you!\n'
"""
def get_answer(question):
    try:
        
        message = client.messages.create(
            model = 'claude-haiku-4-5',
            max_tokens= 512,
            system = system_prompt,
            messages=[{"role": "user", "content": question}]
        )

        answer = message.content[0].text
        return answer

    except anthropic.APIConnectionError:
        return "No internet connection. Check your connection and try again."
    except anthropic.AuthenticationError:
        return "Your API key is incorrect or expired. Check your .env file."

    except anthropic.RateLimitError:
        return "Too many requests. Please wait and try again."

    except anthropic.APIStatusError as error:
        return f"Anthropic API error: {error.status_code}"

    except anthropic.APIError as error:
        return f"An unexpected Anthropic error occurred: {error}"


def run_assistant():
    print("=" * 55)
    print("      NAIROBI PROPERTIES ASSISTANT")
    print("=" * 55)

    print("\nWelcome! How can I help you today?")
    print("Type 'exit' to close the assistant.\n")

    while True:
        question = input("User: ").strip()

        if question.lower() in ['exit', 'quit']:
            print('\nThank you for contacting us. Goodbye!')
            break

        if not question:
            print("Please enter a question.\n")
            continue

        answer = get_answer(question)
        print("\nAssistant:", answer)

run_assistant()