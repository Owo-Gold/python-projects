import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from pathlib import Path

Task_File = Path(__file__).with_name("test_task.json")

def load_task():
        if not Task_File.exists():
            default_task = [
                 {"id": 1, "title": "Set up API router", "status": "done"},
                 {"id": 2, "title": "connect database", "status": "pending"}
            ]
            save_task(default_task)
            return default_task

        with Task_File.open("r", encoding="utf-8") as file:
            return json.load(file)

def save_task(tasks):
    with Task_File.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


TASKS = load_task()
class Handler(BaseHTTPRequestHandler):
    
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        status_filter = params.get("status", [None])[0]
        status_code = 404
        payload = {"error": "Not found"}

        if parsed.path == "/health":
            status_code = 200
            payload = {"status": "ok"}

        elif parsed.path == "/tasks":
            status_code = 200

            if status_filter:             
                payload = [task for task in TASKS if task["status"] == status_filter]
            else:
                payload = TASKS

        elif parsed.path.startswith("/tasks/") and parsed.path.endswith("/delete"):
            raw_id = parsed.path.removeprefix("/tasks/").removesuffix("/delete")

            if raw_id.isdigit():
                task_id = int(raw_id)
                for index, task in enumerate(TASKS):
                    if task["id"] == task_id:
                        removed = TASKS.pop(index)
                        save_task(TASKS)
                        status_code = 200
                        payload = {"delete": removed}
                        break
                else:
                    status_code = 404
                    payload ={"error": "Task not found"}

            else:
                status_code = 400
                payload = {"error": "Invalid ID"}

        elif parsed.path.startswith("/tasks/add"):
            new_id = params.get("id")[0] if params.get("id") else ""
            new_title = params.get("title")[0] if params.get("title") else ""
            new_status = params.get("status")[0] if params.get("status") else ""

            title = new_title.strip()
            status = new_status.strip()
            #

            if not new_id.isdigit():
                status_code = 400
                payload = {"error": "Invalid or missing id"}

            elif not title or not status:
                status_code = 400
                payload = {"error": "Missing title or status"}

            else:
                raw_id = int(new_id)
                if any(task["id"] == raw_id for task in TASKS):
                    status_code = 400
                    payload = {"error": "Task id already exist"}

                else:
                    new_task={
                        "id": raw_id,
                        "title": title,
                        "status": status
                    }
                    TASKS.append(new_task)
                    save_task(TASKS)
                    status_code = 200
                    payload = {"added": new_task} 


        elif parsed.path.startswith("/tasks/") and parsed.path.endswith("/toggle"):
            raw_id = parsed.path.removeprefix("/tasks/").removesuffix("/toggle")

            if  raw_id.isdigit():
                task_id = int(raw_id)
                for index, task in enumerate(TASKS):
                    if task["id"] == task_id:
                        if task["status"] == "done":
                            task["status"] = "pending"

                        elif task["status"] == "pending":
                            task["status"] = "done"

                        else:
                            task["status"] = "done"
                        save_task(TASKS)
                        status_code = 200
                        payload = {"updated": task_id}
                        break
                else:
                    status_code = 404
                    payload = {"error": "No Task with that id"}

            else:
                status_code = 400
                payload = {"error": "Invalid ID"}
                
        elif parsed.path.startswith("/tasks/"):

            raw_id = parsed.path.removeprefix("/tasks/")
            if raw_id.isdigit():
                task_id = int(raw_id)
                matched = next((task for task in TASKS if task["id"] == task_id), None)

                if matched:
                    status_code = 200
                    payload = matched

            else:
                status_code = 404
                payload = {"error": "Not found"}

        else:
            status_code = 400
            payload = {"error": "Not found"}

        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body) 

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
                 title = data.get("title", "").strip()
                 if not title:
                      status_code = 400
                      payload = {"error": "Title is required"}

                 else:
                     next_id = max((task["id"] for task in TASKS), default=0) +1
                     new_task = {
                         "id": next_id,
                         "title": title,
                         "status": data.get("status", "pending")
                     }
                     TASKS.append(new_task)
                     save_task(TASKS)
                     status_code = 201
                     payload = new_task

         body = json.dumps(payload).encode("utf-8")
         self.send_response(status_code)
         self.send_header("Content-Type", "application/json")
         self.end_headers()
         self.wfile.write(body)

server = HTTPServer(("127.0.0.1",8000), Handler)

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer Stoped")
