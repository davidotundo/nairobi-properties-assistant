# Nairobi Properties Assistant

An AI-powered command-line property assistant that uses **Anthropic's Claude Haiku 4.5** to extract property requirements from customer messages.

The assistant identifies key property details and presents them in a structured format, helping property agents understand customer needs more efficiently.

## Features

- Extracts property type.
- Identifies the required number of bedrooms.
- Extracts the preferred location.
- Identifies the customer's budget in Kenyan Shillings (KES).
- Determines whether the customer wants to rent or buy.
- Handles missing information using `unspecified`.
- Provides responses to incomplete customer enquiries.
- Handles API errors, including connection, authentication, and rate-limit errors.
- Supports continuous conversations through a command-line interface.

## Extracted Information

The assistant identifies the following fields:

| Field | Description |
|---|---|
| `property_type` | Type of property requested |
| `bedrooms` | Number of bedrooms |
| `location` | Preferred property location |
| `budget_kes` | Customer's budget in KES |
| `rental_or_sale` | Whether the customer wants to rent or buy |

## Technologies Used

- Python
- Anthropic API (Claude Haiku 4.5)
- python-dotenv

## Project Structure

```text
nairobi-properties-assistant/
│
├── main.py
├── .env
├── .gitignore
└── README.md
└── requirements.txt
```

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/davidotundo/nairobi-properties-assistant.git
cd nairobi-properties-assistant
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

Activate it:

Windows:
```bash
venv\Scripts\activate
```

Linux/macOS:
```bash
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install anthropic python-dotenv
```

**4. Configure your API key**

Create a `.env` file in the project directory:

```env
ANTHROPIC_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your Anthropic API key.

## Usage

Run the application:

```bash
python main.py
```

Enter a customer enquiry when prompted.

**Example input:**

```text
I am looking for a 3-bedroom apartment in Kilimani
with a budget of KES 80,000 per month.
I want to rent.
```

**Expected extracted information:**

```text
property_type: apartment
bedrooms: 3
location: Kilimani
budget_kes: 80000
rental_or_sale: rent
```

To close the assistant, type:

```text
exit, quit
```

## Security

- Store API credentials in the `.env` file.
- Never commit API keys to GitHub.
- Add `.env` to `.gitignore`.

## Author

**David Otundo**

Python Developer | Automation & AI Tools