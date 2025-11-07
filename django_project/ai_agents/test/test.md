 test `/api/agent/` endpoint using **Postman** and **Python (requests)**.

---

###  1. **Test with Postman**

**Steps:**

1. Open Postman → click **New → HTTP Request**.
2. Set:

   * **Method:** `POST`
   * **URL:** `http://127.0.0.1:8000/api/agent/`
3. Go to the **Body** tab → select **raw → JSON**.
4. Paste:

   ```json
   {
     "query": "What is 12 * 8?"
   }
   ```
5. Click **Send** 
6. You should get a response like:

   ```json
   {
     "response": "The answer is 96."
   }
   ```

---

###  2. **Test with Python (`requests` library)**

Save this as `test_agent.py`:

```python
import requests

url = "http://127.0.0.1:8000/api/agent/"
data = {"query": "Explain Python decorators."}

response = requests.post(url, json=data)
print(response.json())
```

Then run:

```bash
python test_agent.py
```

You’ll see the same response in your terminal.

---

