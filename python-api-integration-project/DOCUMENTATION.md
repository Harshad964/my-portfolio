# Technical Report: Python REST API Communication & JSON Processing

**Student Name:** Harshad Ayatode  
**College:** SVERI's College of Engineering, Pandharpur  
**Degree:** B.Tech Computer Science & Engineering (Class of 2027)  
**Topic:** REST API Consumption, Nested JSON Parsing & Network Exception Handling  
**GitHub:** [https://github.com/Harshad964](https://github.com/Harshad964)  

---

## 1. Introduction
Modern software engineering requires distributed applications to communicate over HTTP/HTTPS protocols using RESTful architectures. This project demonstrates end-to-end API client engineering in Python:
- Constructing parameterized HTTP GET requests
- Parsing and deserializing JSON responses
- Implementing in-memory querying, filtering, and aggregation
- Protecting services from external network failure modes

---

## 2. API Communication Lifecycle

```
+-------------------------------------------------------------+
|                     PYTHON CLIENT SCRIPT                    |
|                      (api_client.py)                        |
+-------------------------------------------------------------+
                              │
                              ▼ [1. HTTP GET with Headers/Params]
+-------------------------------------------------------------+
|                   REMOTE REST API ENDPOINT                  |
|          (https://jsonplaceholder.typicode.com)             |
+-------------------------------------------------------------+
                              │
                              ▼ [2. Response: Status Code + JSON]
+-------------------------------------------------------------+
|                   STATUS CODE & HEADER CHECK                |
|               - 200 OK -> response.json()                   |
|               - 4xx/5xx -> raise_for_status()               |
+-------------------------------------------------------------+
                              │
                              ▼ [3. Data Transformation]
               ┌──────────────┴──────────────┐
               ▼                             ▼
   [Keyword Filter Engine]       [Nested Dictionary Parser]
               │                             │
               └──────────────┬──────────────┘
                              │
                              ▼ [4. Storage & Reporting]
+-------------------------------------------------------------+
|   - Terminal Output Format                                  |
|   - Exported 'filtered_api_results.json'                    |
+-------------------------------------------------------------+
```

---

## 3. Key Components & Implementation Details

### 3.1 HTTP Client Setup (`requests`)
The `requests` module abstracts lower-level socket handling into clean Pythonic interfaces:
```python
response = requests.get(
    url="https://jsonplaceholder.typicode.com/posts",
    params={"userId": 1},
    headers={"Accept": "application/json"},
    timeout=8
)
```

### 3.2 Nested JSON Traversal
JSON responses with nested objects (e.g. `user -> address -> geo -> lat/lng`) are navigated safely using dictionary `.get()` calls with sensible defaults to prevent `KeyError` crashes:
```python
address = user.get("address", {})
city = address.get("city", "Unknown")
company_name = user.get("company", {}).get("name", "Unknown")
```

### 3.3 Dynamic Filtering Algorithm
Filtering records by matching criteria:
```python
filtered_posts = [
    post for post in all_posts
    if search_keyword.lower() in post.get("title", "").lower()
    or search_keyword.lower() in post.get("body", "").lower()
]
```

### 3.4 Error Simulation & Defensive Architecture
External network boundaries are inherently unpredictable. The script safeguards application stability through hierarchical exception containment:
1. `requests.exceptions.Timeout`: Handles hanging requests.
2. `requests.exceptions.ConnectionError`: Handles network drops and DNS resolution issues.
3. `requests.exceptions.HTTPError`: Catches invalid resource requests (404) or server errors (500).
4. `json.JSONDecodeError`: Protects against corrupt responses.

---

## 4. Verification & Output Demonstration

### Running the Script:
```bash
python api_client.py
```

### Generated Output Evidence:
- **Status 200 OK:** Successfully received and parsed 10 users and 100 posts.
- **Search Logic:** Isolated 89 matching posts matching query term `'qui'`.
- **Aggregation:** Grouped and computed top 5 most commented posts from 500 comments.
- **Simulated 404 & Connection Failures:** Caught gracefully without raising unhandled exceptions.
- **JSON File Generation:** Successfully exported `filtered_api_results.json`.

---

## 5. Conclusion
This implementation adheres to industry best practices in API integration:
- Safe timeout configurations prevent infinite connection hanging.
- Comprehensive logging provides observability for debugging.
- Decoupled parsing logic makes functions easily testable and reusable in microservice and web backends.
