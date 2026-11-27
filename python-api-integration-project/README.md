# Python REST API Communication & JSON Processing System

**Author:** Harshad Ayatode  
**Role:** Aspiring Software Developer  
**GitHub:** [https://github.com/Harshad964](https://github.com/Harshad964)  
**Tech Stack:** Python 3.x, Requests Library, JSON, REST APIs  

---

## 📌 Project Overview
This project demonstrates how Python communicates with external **REST APIs**, parses multi-level nested **JSON responses**, applies custom **filtering and search logic**, and handles all categories of network and HTTP errors gracefully.

---

## 🚀 Key Requirements & Features

### 1. Fetching API Data (`requests` library)
- Dispatches HTTP `GET` requests with parameterized queries (`params={'userId': 1}`).
- Sends standard client headers (`User-Agent`, `Accept: application/json`).
- Automatically checks status codes via `response.raise_for_status()`.

### 2. JSON Response Parsing & Extraction
- Parses payloads with `response.json()` into native Python dictionaries and lists.
- Navigates deeply nested JSON objects (e.g., `user['address']['city']`, `user['company']['name']`).
- Re-serializes filtered results into local persistent storage (`filtered_api_results.json`) using `json.dump()`.

### 3. Filtering & Search Logic
- **Keyword Search:** Case-insensitive substring matching across post titles and bodies.
- **Nested Search:** Filters user lists by city name and company affiliation.
- **Data Aggregation:** Aggregates and ranks post engagement (calculates comment counts per post).

### 4. Comprehensive Error Handling
Protects the application against critical network failures:
- `ConnectionError`: Server offline, invalid domain, or disconnected internet.
- `Timeout`: Request taking longer than the specified threshold.
- `HTTPError`: 4xx (Client errors like 404 Not Found) and 5xx (Server errors).
- `JSONDecodeError`: Corrupt or non-JSON response bodies.

---

## 📂 Directory Structure

```
python-api-integration-project/
├── api_client.py              # Main Python script with detailed comments
├── filtered_api_results.json  # Output exported JSON file
├── README.md                  # Project documentation & usage instructions
└── DOCUMENTATION.md           # In-depth technical report & architecture
```

---

## 💻 How to Run

1. **Install requirements:**
   ```bash
   pip install requests
   ```

2. **Execute the script:**
   ```bash
   python api_client.py
   ```

---

## 📸 Sample Input & Output Verification

### Console Execution Output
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
[INFO] Response Received! HTTP Status Code: 200
Fetched 10 posts published by User ID 1.

--- [Step 3: Searching & Filtering Across All Posts] ---
[INFO] Search query: 'qui' -> Found 89 matching records out of 100 total.
Top 3 Matches for keyword 'qui':
 • [Post #1] sunt aut facere repellat provident occaecati excepturi optio reprehenderit
 • [Post #2] qui est esse
 • [Post #3] ea molestias quasi exercitationem repellat qui ipsa sit aut

--- [Step 4: Analytical Aggregation on Comments] ---
Top 5 Most Discussed Posts (Post ID -> Comment Count):
 • Post ID #1  : 5 comments
 • Post ID #2  : 5 comments
 • Post ID #3  : 5 comments

======================================================================
  SIMULATING API ERROR SCENARIOS (Testing Exception Handling)
======================================================================

[Test 1] Testing 404 Client Error handling...
[ERROR] [HTTP ERROR] Server returned error status code: 404 Client Error: Not Found

[Test 2] Testing Connection Failure handling...
[ERROR] [NETWORK ERROR] Failed to connect to server: https://invalid-non-existent-domain-12345.xyz/api

[Test 3] Testing Request Timeout handling (timeout=0.001s)...
[ERROR] [NETWORK ERROR] Failed to connect / timed out

[EXPORT] Processed API results successfully saved to 'filtered_api_results.json'

======================================================================
  ALL API & JSON WORKFLOWS EXECUTED SUCCESSFULLY
======================================================================
```

---

## 🛡️ Exception Handling Matrix

| Error Type | Trigger Scenario | Handling Strategy |
| :--- | :--- | :--- |
| **HTTPError (404 / 500)** | Accessing non-existent endpoints or server crashes. | Captured via `response.raise_for_status()`, logs message, prevents crash. |
| **ConnectionError** | DNS failure, unresolvable domain, network disconnected. | Caught via `requests.exceptions.ConnectionError` with clear advisory log. |
| **Timeout** | Slow network or non-responsive remote host. | Strict timeout boundary enforced (`timeout=8s`), logs `Timeout` exception. |
| **JSONDecodeError** | Endpoint returning plain HTML/XML instead of JSON. | Safely catches parse error and returns fallback `None`. |
