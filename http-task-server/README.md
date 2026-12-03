# HTTP Task Server (`server.py`)

A lightweight task management server built with Python's standard library (`http.server`) and JSON file persistence.

## Overview
- **`server.py`**: Handles `GET` and `POST` routes, parses JSON request bodies, manages task operations, returns HTTP status codes, and persists task state to JSON.

## Features
- **Routing (`GET` & `POST`)**: Supports health checks, listing/viewing tasks, adding/creating tasks, toggling task status, and deleting tasks.
- **JSON Persistence**: Loads tasks on startup and saves updates back to a JSON file so changes persist across restarts.
- **Validation & Error Handling**: Checks inputs such as task titles and request payloads, returning appropriate status codes (`200`, `201`, `400`, `404`) for invalid requests or missing items.

## How to Run
- With your terminal open in the project folder, run:
  ```bash
  python server.py
    ```
## What I Built & Practiced
- Building a custom BaseHTTPRequestHandler and routing requests cleanly without external web frameworks.
- Reading request bodies, validating inputs, returning proper HTTP status codes, and persisting JSON state to disk.