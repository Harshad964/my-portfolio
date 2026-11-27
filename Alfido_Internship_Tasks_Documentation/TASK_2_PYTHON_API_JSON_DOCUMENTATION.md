# ALFIDO TECH INTERNSHIP - TASK 2 SUBMISSION REPORT
## Topic: Python REST API Communication and JSON Data Handling

---

### 👨‍💻 Student Information
- **Student Name:** Harshad Shashikant Ayatode
- **College:** SVERI's College of Engineering, Pandharpur
- **Degree:** B.Tech in Computer Science & Engineering (Class of 2027)
- **Role:** Python / Software Developer Intern
- **GitHub Profile:** [https://github.com/Harshad964](https://github.com/Harshad964)
- **Task GitHub Repository Link:** [https://github.com/Harshad964/my-portfolio/tree/main/python-api-integration-project](https://github.com/Harshad964/my-portfolio/tree/main/python-api-integration-project)

---

### 1. Objective & Requirements
- Understand how Python communicates with external REST APIs using the `requests` library.
- Parse and deserialize complex, multi-level nested JSON responses.
- Implement search filtering and analytical aggregations on live data.
- Handle critical network exceptions (`HTTPError`, `ConnectionError`, `Timeout`, `JSONDecodeError`).

---

### 2. Architecture & Implementation Highlights
1. **HTTP Client:** Dispatches GET requests with custom headers (`User-Agent`) and query parameters (`userId=1`).
2. **Safe JSON Traversal:** Navigates deeply nested JSON objects (`user['address']['city']`) using dictionary `.get()` calls to prevent `KeyError` crashes.
3. **Filtering Logic:** Case-insensitive substring search across post titles and bodies.
4. **Data Aggregation:** Aggregates and ranks post engagement from hundreds of comments.
5. **Fault Tolerance:** Enforces strict 8-second timeout boundaries and verifies HTTP 200 responses with `response.raise_for_status()`.
6. **Persistence:** Exports filtered data to `filtered_api_results.json`.

---

### 3. Core Source Code Snippet (`api_client.py`)

```python
import requests
from requests.exceptions import ConnectionError, Timeout, HTTPError

def fetch_api_data(url: str, params=None, timeout: int = 8):
    """Fetches raw JSON response from REST API with defensive error handling."""
    headers = {"User-Agent": "HarshadAyatode-API-Client/1.0", "Accept": "application/json"}
    try:
        response = requests.get(url, params=params, headers=headers, timeout=timeout)
        response.raise_for_status()
        return response.json()
    except ConnectionError:
        print(f"[NETWORK ERROR] Failed to connect to server: {url}")
    except Timeout:
        print(f"[TIMEOUT ERROR] Request timed out after {timeout} seconds.")
    except HTTPError as http_err:
        print(f"[HTTP ERROR] Server returned error status: {http_err}")
    return None
```

---

### 4. Verified Execution Output & Screenshots

```text
======================================================================
  PYTHON REST API & JSON HANDLING SYSTEM
  Developer: Harshad Ayatode
======================================================================

--- [Step 1: Fetching & Parsing User Records] ---
[INFO] Dispatching GET request to: https://jsonplaceholder.typicode.com/users
[INFO] Response Received! HTTP Status Code: 200

Fetched 10 user profiles from API.
----------------------------------------------------------------------
ID   | Name                   | Email                     | City           
----------------------------------------------------------------------
1    | Leanne Graham          | Sincere@april.biz         | Gwenborough    
2    | Ervin Howell           | Shanna@melissa.tv         | Wisokyburgh    
3    | Clementine Bauch       | Nathan@yesenia.net        | McKenziehaven  
4    | Patricia Lebsack       | Julianne.OConner@kory.org | South Elvis    
5    | Chelsey Dietrich       | Lucio_Hettinger@annie.ca  | Roscoeview     
----------------------------------------------------------------------

--- [Step 2: Fetching Posts via Query Parameters] ---
[INFO] Dispatching GET request with Params: {'userId': 1}
Fetched 10 posts published by User ID 1.

--- [Step 3: Searching & Filtering Across All Posts] ---
[INFO] Search query: 'qui' -> Found 89 matching records out of 100 total.
Top Matches for keyword 'qui':
 • [Post #1] sunt aut facere repellat provident occaecati excepturi optio reprehenderit
 • [Post #2] qui est esse
 • [Post #3] ea molestias quasi exercitationem repellat qui ipsa sit aut

======================================================================
  SIMULATING API ERROR SCENARIOS (Testing Exception Handling)
======================================================================
[Test 1] 404 Client Error: [ERROR] 404 Client Error: Not Found
[Test 2] Connection Failure: [ERROR] Failed to connect to server
[Test 3] Request Timeout: [ERROR] Request timed out safely without crash.

[EXPORT] Processed API results successfully saved to 'filtered_api_results.json'
```

---

### 5. Task Submission Links
- **Task GitHub URL:** [https://github.com/Harshad964/my-portfolio/tree/main/python-api-integration-project](https://github.com/Harshad964/my-portfolio/tree/main/python-api-integration-project)
- **Direct Script Link:** [https://github.com/Harshad964/my-portfolio/blob/main/python-api-integration-project/api_client.py](https://github.com/Harshad964/my-portfolio/blob/main/python-api-integration-project/api_client.py)
