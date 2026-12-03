import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

import task_service


class Handler(BaseHTTPRequestHandler):
    def send_json(self, payload, status_code):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        status_filter = params.get("status", [None])[0]
        parts = [seg for seg in parsed.path.split("/") if seg]

        status_code = 404
        payload = {"error": "Not found"}

        if parts == ["health"]:
            status_code = 200
            payload = {"status": "ok"}

        elif parts == ["tasks"]:
            status_code = 200
            payload = task_service.list_tasks(status=status_filter)

        elif len(parts) == 2 and parts[0] == "tasks" and parts[1] == "add":
            raw_id = params.get("id", [""])[0]
            raw_title = params.get("title", [""])[0]
            raw_status = params.get("status", [""])[0]

            if not raw_id.isdigit():
                status_code = 400
                payload = {"error": "Invalid or missing id"}
            elif not raw_title.strip() or not raw_status.strip():
                status_code = 400
                payload = {"error": "Missing title or status"}
            else:
                created, error = task_service.create_task(
                    title=raw_title,
                    status=raw_status,
                    task_id=int(raw_id),
                )
                if error:
                    status_code = 400
                    payload = {"error": error}
                else:
                    status_code = 200
                    payload = {"added": created}

        elif len(parts) == 2 and parts[0] == "tasks":
            task_id = task_service.parse_task_id(parts[1])
            if task_id is None:
                status_code = 400
                payload = {"error": "Invalid ID"}
            else:
                matched = task_service.get_task(task_id)
                if matched:
                    status_code = 200
                    payload = matched
                else:
                    status_code = 404
                    payload = {"error": "Not found"}

        elif len(parts) == 3 and parts[0] == "tasks" and parts[2] == "toggle":
            task_id = task_service.parse_task_id(parts[1])
            if task_id is None:
                status_code = 400
                payload = {"error": "Invalid ID"}
            else:
                updated = task_service.toggle_task(task_id)
                if updated:
                    status_code = 200
                    payload = {"updated": task_id}
                else:
                    status_code = 404
                    payload = {"error": "No Task with that id"}

        elif len(parts) == 3 and parts[0] == "tasks" and parts[2] == "delete":
            task_id = task_service.parse_task_id(parts[1])
            if task_id is None:
                status_code = 400
                payload = {"error": "Invalid ID"}
            else:
                removed = task_service.delete_task(task_id)
                if removed is not None:
                    status_code = 200
                    payload = {"delete": removed}
                else:
                    status_code = 404
                    payload = {"error": "Task not found"}

        self.send_json(payload, status_code)

    def do_POST(self):
        parsed = urlparse(self.path)

        if parsed.path != "/tasks":
            status_code = 404
            payload = {"error": "Not found"}
        else:
            length = int(self.headers.get("Content-Length", 0))
            raw_body = self.rfile.read(length).decode("utf-8") if length > 0 else "{}"

            try:
                data = json.loads(raw_body)
            except json.JSONDecodeError:
                status_code = 400
                payload = {"error": "Invalid JSON"}
            else:
                created, error = task_service.create_task(
                    title=data.get("title", ""),
                    status=data.get("status", "pending"),
                )
                if error:
                    status_code = 400
                    payload = {"error": error}
                else:
                    status_code = 201
                    payload = created

        self.send_json(payload, status_code)

server = HTTPServer(("127.0.0.1", 8000), Handler)

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer Stoped")