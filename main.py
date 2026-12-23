import http.server, functools
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=".")
print("ASHFALL running at http://localhost:8000")
http.server.HTTPServer(("127.0.0.1", 8000), handler).serve_forever()
