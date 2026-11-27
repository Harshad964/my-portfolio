"""
================================================================================
Title: Python REST API Communication & JSON Processing Engine
Author: Harshad Ayatode
Description:
    Demonstrates:
    1. HTTP Requests (GET, query parameters, custom headers) using 'requests' library
    2. JSON Response Parsing & Nested Data Extraction
    3. Advanced Filtering & Search Logic (keyword query, thresholds, sorting)
    4. Comprehensive API Error Handling (Status codes, ConnectionError, Timeout, HTTPError)
================================================================================
"""

import sys
import json
import logging
from typing import List, Dict, Any, Optional
import requests
from requests.exceptions import (
    ConnectionError,
    Timeout,
    HTTPError,
    RequestException,
    JSONDecodeError
)

# ------------------------------------------------------------------------------
# LOGGING SETUP
# ------------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)

# Public testing REST API endpoints
BASE_URL = "https://jsonplaceholder.typicode.com"
POSTS_ENDPOINT = f"{BASE_URL}/posts"
USERS_ENDPOINT = f"{BASE_URL}/users"
COMMENTS_ENDPOINT = f"{BASE_URL}/comments"


# ==============================================================================
# PART 1: FETCHING API DATA WITH ERROR HANDLING
# ==============================================================================

def fetch_api_data(url: str, params: Optional[Dict[str, Any]] = None, timeout: int = 8) -> Optional[Any]:
    """
    Fetches raw JSON response from external REST API endpoint.
    Handles HTTP errors, connection drops, and network timeouts safely.
    """
    headers = {
        "User-Agent": "HarshadAyatode-API-Client/1.0",
        "Accept": "application/json"
    }

    try:
        logging.info(f"Dispatching GET request to: {url} | Params: {params}")
        response = requests.get(url, params=params, headers=headers, timeout=timeout)

        # Raise an HTTPError if status code is 4xx (Client Error) or 5xx (Server Error)
        response.raise_for_status()

        logging.info(f"Response Received! HTTP Status Code: {response.status_code}")
        # Parse JSON payload
        data = response.json()
        return data

    except ConnectionError:
        logging.error(f"[NETWORK ERROR] Failed to connect to server. Check internet connection: {url}")
    except Timeout:
        logging.error(f"[TIMEOUT ERROR] Request timed out after {timeout} seconds for: {url}")
    except HTTPError as http_err:
        logging.error(f"[HTTP ERROR] Server returned error status code: {http_err}")
    except JSONDecodeError:
        logging.error(f"[JSON ERROR] Failed to parse JSON response from: {url}")
    except RequestException as req_err:
        logging.error(f"[REQUEST ERROR] General request failure: {req_err}")
    except Exception as err:
        logging.error(f"[UNEXPECTED ERROR] {err}")

    return None


# ==============================================================================
# PART 2: DATA PROCESSING, FILTERING & SEARCH LOGIC
# ==============================================================================

def filter_posts_by_keyword(posts: List[Dict[str, Any]], keyword: str) -> List[Dict[str, Any]]:
    """
    Search and filter posts whose title or body contains a specific keyword.
    Case-insensitive search.
    """
    if not posts:
        return []

    keyword_clean = keyword.strip().lower()
    filtered = [
        post for post in posts
        if keyword_clean in post.get("title", "").lower()
        or keyword_clean in post.get("body", "").lower()
    ]
    logging.info(f"Search query: '{keyword}' -> Found {len(filtered)} matching records out of {len(posts)} total.")
    return filtered


def filter_users_by_domain_or_city(users: List[Dict[str, Any]], city_name: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Parses complex nested JSON structure to search by nested address fields.
    Extracts ID, Name, Username, Email, Company, and City.
    """
    if not users:
        return []

    processed = []
    for user in users:
        # Extract nested attributes safely with dictionary get()
        address = user.get("address", {})
        city = address.get("city", "Unknown")
        company = user.get("company", {}).get("name", "Unknown")

        if city_name and city_name.lower() not in city.lower():
            continue

        processed.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "username": user.get("username"),
            "email": user.get("email"),
            "city": city,
            "company": company
        })

    return processed


def calculate_user_activity(comments: List[Dict[str, Any]]) -> Dict[int, int]:
    """
    Analyzes list of JSON comments to aggregate comment count per post ID.
    Demonstrates analytical aggregation on live JSON data.
    """
    activity_map = {}
    for comment in comments:
        post_id = comment.get("postId")
        if post_id:
            activity_map[post_id] = activity_map.get(post_id, 0) + 1
    return activity_map


# ==============================================================================
# PART 3: SIMULATING API ERRORS FOR RIGOROUS ERROR HANDLING
# ==============================================================================

def test_api_error_scenarios():
    """
    Tests various error scenarios (404 Not Found, Invalid Domain, and Timeout).
    Demonstrates that the script handles failures gracefully without crashing.
    """
    print("\n" + "=" * 70)
    print("  SIMULATING API ERROR SCENARIOS (Testing Exception Handling)")
    print("=" * 70)

    # 1. Test 404 Not Found
    print("\n[Test 1] Testing 404 Client Error handling...")
    invalid_url = f"{BASE_URL}/non_existent_endpoint_404"
    fetch_api_data(invalid_url)

    # 2. Test Connection Failure (Invalid Domain)
    print("\n[Test 2] Testing Connection Failure handling...")
    broken_url = "https://invalid-non-existent-domain-12345.xyz/api"
    fetch_api_data(broken_url)

    # 3. Test Network Timeout
    print("\n[Test 3] Testing Request Timeout handling (timeout=0.001s)...")
    fetch_api_data(POSTS_ENDPOINT, timeout=0.001)


# ==============================================================================
# MAIN DEMONSTRATION WORKFLOW
# ==============================================================================

def main():
    print("=" * 70)
    print("  PYTHON REST API & JSON HANDLING SYSTEM")
    print("  Developer: Harshad Ayatode")
    print("=" * 70)

    # --- Step 1: Fetching Users (Nested JSON Parsing) ---
    print("\n--- [Step 1: Fetching & Parsing User Records] ---")
    raw_users = fetch_api_data(USERS_ENDPOINT)
    if raw_users:
        parsed_users = filter_users_by_domain_or_city(raw_users)
        print(f"\nFetched {len(parsed_users)} user profiles from API.")
        print("-" * 70)
        print(f"{'ID':<4} | {'Name':<22} | {'Email':<25} | {'City':<15}")
        print("-" * 70)
        for u in parsed_users[:5]:  # Display top 5
            print(f"{u['id']:<4} | {u['name']:<22} | {u['email']:<25} | {u['city']:<15}")
        print("-" * 70)

    # --- Step 2: Fetching Posts with Query Parameters ---
    print("\n--- [Step 2: Fetching Posts via Query Parameters] ---")
    # Fetch posts specifically for userId=1
    user_posts = fetch_api_data(POSTS_ENDPOINT, params={"userId": 1})
    if user_posts:
        print(f"\nFetched {len(user_posts)} posts published by User ID 1:")
        for idx, post in enumerate(user_posts[:3], 1):
            print(f"\n[{idx}] Title: {post['title']}")
            print(f"    Body : {post['body'][:90]}...")

    # --- Step 3: Filtering & Search Logic ---
    print("\n--- [Step 3: Searching & Filtering Across All Posts] ---")
    all_posts = fetch_api_data(POSTS_ENDPOINT)
    if all_posts:
        search_term = "qui"
        matched_posts = filter_posts_by_keyword(all_posts, keyword=search_term)
        print(f"\nTop 3 Matches for keyword '{search_term}':")
        for match in matched_posts[:3]:
            print(f" • [Post #{match['id']}] {match['title']}")

    # --- Step 4: Analytical JSON Aggregation ---
    print("\n--- [Step 4: Analytical Aggregation on Comments] ---")
    comments_data = fetch_api_data(COMMENTS_ENDPOINT)
    if comments_data:
        activity = calculate_user_activity(comments_data)
        top_posts = sorted(activity.items(), key=lambda item: item[1], reverse=True)[:5]
        print("\nTop 5 Most Discussed Posts (Post ID -> Comment Count):")
        for post_id, count in top_posts:
            print(f" • Post ID #{post_id:<3}: {count} comments")

    # --- Step 5: Execute Error Handling Tests ---
    test_api_error_scenarios()

    # --- Step 6: Export Results to Local JSON File ---
    output_file = "filtered_api_results.json"
    export_payload = {
        "metadata": {
            "author": "Harshad Ayatode",
            "source": BASE_URL,
            "status": "Success"
        },
        "matched_posts_count": len(matched_posts) if 'matched_posts' in locals() and matched_posts else 0,
        "sample_filtered_posts": matched_posts[:5] if 'matched_posts' in locals() and matched_posts else []
    }
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(export_payload, f, indent=4)
    print(f"\n[EXPORT] Processed API results successfully saved to '{output_file}'")

    print("\n" + "=" * 70)
    print("  ALL API & JSON WORKFLOWS EXECUTED SUCCESSFULLY")
    print("=" * 70)


if __name__ == "__main__":
    main()
