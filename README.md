# code_explainer_agent

## Overview

**code_explainer_agent** is an AI-powered coding tutor agent developed with Google ADK and the Gemini-2.5-flash model. It is designed to help beginners understand coding concepts, code snippets, and error messages with clarity. The agent provides responses in a structured, beginner-friendly format, aiming to make learning to code more approachable and less intimidating.

## Features

- Explains coding concepts clearly and simply.
- Breaks down code snippets for easier understanding.
- Interprets and explains error messages.
- Structured response format for consistency and clarity.
- Avoids technical jargon to be approachable for beginners.
- Deployed as a FastAPI application.

## How It Works

When a user interacts with the agent, it provides answers in the following structured format:

- **EXPLANATION:** A concise and clear explanation of the concept, code, or error.
- **BREAKDOWN:** Step-by-step details or analysis for deeper understanding.
- **EXAMPLE:** A relevant coding example.
- **ANALOGY:** (For concepts) A real-world analogy to make the idea relatable.
- **COMMON MISTAKES:** (For errors) Highlights frequent pitfalls related to the error.

This format helps ensure that responses are informative, accessible, and consistent.

## Tech Stack

- **Google ADK**: For agent development and orchestration.
- **Gemini-2.5-flash**: LLM model for response generation.
- **FastAPI**: Web framework for serving the agent.
- **Python**: Primary programming language.

## Setup Instructions

### Local Run with uvicorn

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/safaltasaxena/code_explainer_agent.git
   cd code_explainer_agent
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application:**
   ```bash
   uvicorn main:app --reload
   ```

   Replace `main:app` with the appropriate module and application name if different in the codebase.

## Deployment

### Deploying on Google Cloud Run with ADK

1. **Build the Container:**
   - Follow Google Cloud Run’s documentation to build and submit your container image.

2. **Deploy:**
   - Deploy the containerized FastAPI application to Cloud Run.
   - Configure environment variables and authentication credentials as needed.

For complete deployment details, refer to the [Google Cloud Run documentation](https://cloud.google.com/run/docs/deploying) and Google ADK integration guides.

---

*This project is focused strictly on providing simple and clear explanations for coding concepts, code snippets, and error messages. Features and capabilities are as implemented in the repository.*
