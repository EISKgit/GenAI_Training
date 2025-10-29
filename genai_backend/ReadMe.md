
---

## PREREQUISITES CHECKLIST

Before testing:
You should already have:

* `genai_backend` Django project
* `chat` app
* All code from **Subtasks 3.1–3.5** in place
* Installed packages:

  ```bash
  pip install django djangorestframework langchain langchain-groq
  ```

You have your **GROQ API key** set in environment variables:

```bash
setx GROQ_API_KEY "your_actual_groq_api_key"
```

(Or export in Linux/macOS: `export GROQ_API_KEY="..."`)

---

## STEP 1: Run the Django server

From the project root:

```bash
python manage.py runserver
```

If successful, you’ll see something like:

```
Starting development server at http://127.0.0.1:8000/
```

---

## STEP 2: Open Postman or cURL

Send a POST request to the DRF endpoint:

```
POST http://127.0.0.1:8000/api/chat/
```

With the following JSON body:

```json
{
  "session_id": "test123",
  "message": "Hi, who are you?"
}
```

Expected response (from ChatGroq):

```json
{
  "reply": "Hello! I'm an AI model built by Groq, here to assist you."
}
```

---

## STEP 3: Test Context Retention

Now send a second message with the same session ID:

```json
{
  "session_id": "test123",
  "message": "Can you remember what I said earlier?"
}
```

The response should reflect context awareness, for example:

```json
{
  "reply": "Yes, you greeted me earlier and asked who I am!"
}
```

This confirms your chat history from SQLite was reloaded correctly for this session.

---

## STEP 4: Verify in SQLite

To confirm persistence:

```bash
python manage.py dbshell
```

Then run:

```sql
SELECT * FROM chat_chathistory ORDER BY timestamp;
```

You should see something like:

| id | session_id | role      | message                         | timestamp           |
| -- | ---------- | --------- | ------------------------------- | ------------------- |
| 1  | test123    | user      | Hi, who are you?                | 2025-10-28 11:40:00 |
| 2  | test123    | assistant | Hello! I'm an AI model...       | 2025-10-28 11:40:02 |
| 3  | test123    | user      | Can you remember what I said... | 2025-10-28 11:41:00 |
| 4  | test123    | assistant | Yes, you greeted me earlier...  | 2025-10-28 11:41:02 |

---

## STEP 5: Optional – Django Admin Interface

To view chat history in a friendly UI:

1. In `chat/admin.py`:

   ```python
   from django.contrib import admin
   from .models import ChatHistory

   admin.site.register(ChatHistory)
   ```

2. Create a superuser:

   ```bash
   python manage.py createsuperuser
   ```

3. Visit:
   [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
   Log in and open **ChatHistories** to view saved conversations.

---

## Quick Debug Tips

| Problem                                   | Fix                                                                          |
| ----------------------------------------- | ---------------------------------------------------------------------------- |
| `No module named 'langchain_groq'`        | Run `pip install langchain-groq`                                             |
| `GROQ_API_KEY not found`                  | Ensure you set the environment variable                                      |
| `sqlite3.OperationalError: no such table` | Run `python manage.py makemigrations && python manage.py migrate`            |
| Empty response                            | Check if the `ChatGroq` model name (`llama-3.1-70b`) is correct or available |

---
