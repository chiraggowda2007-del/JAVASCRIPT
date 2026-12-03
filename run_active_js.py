import html
import http.server
import pathlib
import socketserver
import sys
import webbrowser

if len(sys.argv) < 2:
    raise SystemExit("Pass a JavaScript file as the first argument.")

js_file = pathlib.Path(sys.argv[1]).resolve()
if not js_file.is_file():
    raise SystemExit(f"JavaScript file not found: {js_file}")

folder = js_file.parent
script_name = js_file.name
index_file = folder / "index.html"

index_file.write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(js_file.stem)}</title>
</head>
<body>
  <h1>{html.escape(js_file.stem)}</h1>
  <script src="{html.escape(script_name, quote=True)}"></script>
</body>
</html>
""", encoding="utf-8")

Handler = lambda *args, **kwargs: http.server.SimpleHTTPRequestHandler(
    *args, directory=str(folder), **kwargs
)

with socketserver.TCPServer(("127.0.0.1", 0), Handler) as httpd:
    port = httpd.server_address[1]
    webbrowser.open(f"http://127.0.0.1:{port}/index.html")
    print(f"Serving {js_file.name} at http://127.0.0.1:{port}/index.html")
    print("Press Ctrl+C to stop the server.")
    httpd.serve_forever()
