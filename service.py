from http.server import BaseHTTPRequestHandler, HTTPServer
import json
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  data=json.dumps({"project":'docker-health-monitor',"status":"healthy","workflow":'monitor a stream of records and surface threshold changes for containerized service health reporting.'}).encode(); self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(data)
HTTPServer(("0.0.0.0",8080),Handler).serve_forever()
