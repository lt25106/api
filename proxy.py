import os
import random
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ports = {
  "cpp": 8000,
  "js": 3000,
  "py": 5000,
  "go": 6060,
  "java": 8080
}

class Proxy(BaseHTTPRequestHandler):
  def do_GET(self):
    lang = self.path.strip("/") or random.choice(list(ports))
    port = ports.get(lang)

    if port is None:
      self.send_error(404)
      return

    conn = HTTPConnection("127.0.0.1", port)

    try:
      conn.request("GET", "/")
      res = conn.getresponse()
      data = res.read()

      self.send_response(res.status)
      self.send_header("Content-Type", res.getheader("Content-Type", "text/html"))
      self.send_header("Content-Length", str(len(data)))
      self.end_headers()
      self.wfile.write(data)
    except OSError:
      self.send_error(502)
    finally:
      conn.close()


ThreadingHTTPServer(
  ("0.0.0.0", int(os.environ.get("PORT", "10000"))),
  Proxy,
).serve_forever()
