# Twilio Voice Agents – AI-Powered Healthcare Appointment Assistant

An AI-powered voice agent built using **Twilio and OpenAI API** to handle patient phone interactions, understand healthcare-related queries, and facilitate appointment scheduling.

## Overview

Twilio Voice Agents is a conversational AI application designed to simplify patient communication and appointment management through voice interactions.

The system allows patients to communicate naturally over a phone call. Using the OpenAI API, the agent processes patient queries, understands their concerns, and helps determine appropriate appointments based on the information provided.

## Key Features

- **Voice-Based Interaction:** Handles patient conversations through Twilio.
- **AI-Powered Conversations:** Uses OpenAI API to understand and process natural-language queries.
- **Patient Query Handling:** Listens to patient concerns and responds conversationally.
- **Appointment Scheduling:** Supports appointment booking based on patient requirements.
- **Appointment Assignment:** Helps identify and assign appropriate appointments based on patient needs.
- **Environment-Based Configuration:** Uses environment variables to manage API credentials and application settings.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Voice Integration | Twilio |
| AI / LLM | OpenAI API |
| Backend | Flask |
| API Communication | REST APIs, Webhooks |
| Configuration | Python Dotenv |
| HTTP Requests | Requests |

## Project Architecture

1. **Incoming Call:** A patient initiates a phone call through the Twilio phone number.
2. **Voice Processing:** Twilio handles the incoming call and connects it to the application.
3. **AI Processing:** The application uses the OpenAI API to interpret patient queries and conversational context.
4. **Patient Interaction:** The voice agent responds to the patient and gathers relevant information.
5. **Appointment Handling:** The application determines suitable appointment options and supports appointment assignment.
6. **Response:** The patient receives the appropriate conversational response.

## Project Structure

```text
Twilio-Voice-Agents/
│
├── bot.py
├── scenarios.py
├── analyze.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── ARCHITECTURE.md
│
└── recordings/       # Local runtime data; not committed
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/shreyak71/Twilio-Voice-Agents.git
cd Twilio-Voice-Agents
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file using `.env.example` as a template.

Add your own credentials:

```env
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=your_twilio_phone_number
OPENAI_API_KEY=your_openai_api_key
TARGET_NUMBER=your_target_phone_number
NGROK_URL=your_ngrok_url
```

Never commit your actual `.env` file or expose API credentials publicly.

### 5. Run the Application

Start the Flask application using the entry point configured in the project.

Configure your Twilio webhook to point to the appropriate publicly accessible application endpoint.

## Security and Privacy

- API credentials are managed through environment variables.
- Sensitive configuration files are excluded through `.gitignore`.
- Patient recordings and transcripts should not be committed to the public repository.
- Use synthetic data when demonstrating or testing the application publicly.

## Future Enhancements

- Improved conversational memory and context handling.
- Advanced appointment availability integration.
- Enhanced error handling and call management.
- Structured patient-intake workflows.
- Improved logging and monitoring.

## Author

**Shreya Rajendra**

GitHub: [@shreyak71](https://github.com/shreyak71)

---

*This project is intended as a software demonstration and is not a substitute for professional medical advice or a production-ready clinical system.*
