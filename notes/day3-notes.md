# 📓 Lecture Notes: Day 3 - APIs, HTTP Protocols & Secrets

## 1. What is an API?
An **API (Application Programming Interface)** is a set of rules that allows one software program to request service or data from another. Think of it as a restaurant waiter:
*   **You (Client):** Choose a dish from the menu (API documentation) and tell the waiter.
*   **The Waiter (API request):** Takes your order to the kitchen (Server).
*   **The Kitchen (Server):** Prepares the food (Computes/Queries Database).
*   **The Waiter (API response):** Brings the food back to your table.

---

## 2. The HTTP Protocol

Most web APIs operate over the HTTP/HTTPS protocol using standard request verbs:

*   **GET:** Request data from a server (e.g., fetching a user profile or website contents).
*   **POST:** Send new data to a server (e.g., submitting a prompt to Gemini, logging in).
*   **PUT/PATCH:** Update existing data on the server.
*   **DELETE:** Remove data from the server.

### 🏓 Anatomy of an HTTP Request
1.  **URL/Endpoint:** The address (e.g., `https://api.openai.com/v1/chat/completions`).
2.  **Headers:** Metadata about the request (e.g., `Content-Type: application/json` or authentication tokens `Authorization: Bearer KEY`).
3.  **Body:** The actual data payload, usually formatted as **JSON (JavaScript Object Notation)**.

---

## 3. JSON Data Structure
JSON is a lightweight format for storing and transporting data. It is highly readable for both humans and computers.

```json
{
  "model": "gemini-1.5-flash",
  "contents": [
    {
      "role": "user",
      "parts": [{"text": "Hello, AI!"}]
    }
  ]
}
```

---

## 4. API Limits & Secrets

### ⏳ Rate Limits
To prevent overload, API providers implement restrictions on usage:
*   **RPM (Requests Per Minute):** How many times you can ping the API in a minute.
*   **TPM (Tokens Per Minute):** The maximum volume of text data processed in a minute.
*   *Solution:* Implement error handling in code (such as exponential backoff retries) when encountering a `429 Too Many Requests` status code.

### 🛡️ API Credentials Security
API keys act as both a username and password. If a key is leaked:
*   **Financial damage:** Bots scan GitHub commits constantly. Leaked keys are exploited instantly to run expensive scraping or training runs, resulting in massive bills.
*   **Identity theft:** If your key is compromised, attackers can act on your behalf on platforms.
*   *Solution:* Always use `.env` files and add `.env` to `.gitignore`. Never commit keys.
