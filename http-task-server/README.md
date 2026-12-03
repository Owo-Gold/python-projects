# HTTP Task Server

A lightweight task management HTTP API built with Python's standard library (`http.server`) and JSON file persistence.

## Project Structure

- `server.py` — HTTP request handler (`Handler`), URL/query/body parsing, route matching, status code mapping, and JSON response formatting.
- `task_service.py` — Task persistence (`load_task`, `save_task`), ID validation (`parse_task_id`), and task operations (`list_tasks`, `get_task`, `create_task`, `toggle_task`, `delete_task`).
- `test_task.json` — JSON storage file for tasks (created automatically with default tasks on first run if missing).

## How to Run

Start the server from the `http-task-server` directory:

```bash
python server.py
```
## What I Built & Practiced
- Building a custom BaseHTTPRequestHandler and routing requests cleanly without external web frameworks.
- Reading request bodies, validating inputs, returning proper HTTP status codes, and persisting JSON state to disk.