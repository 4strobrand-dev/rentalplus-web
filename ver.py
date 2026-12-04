#!/usr/bin/env python3
"""Vista previa local de sitio/ (sirve los .php como HTML). Uso: python3 ver.py  →  http://localhost:8791"""
import http.server, functools, pathlib

class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".php": "text/html; charset=utf-8",
                      ".webp": "image/webp", ".svg": "image/svg+xml"}
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")  # que siempre se vea la última versión
        super().end_headers()
    def do_GET(self):
        if self.path.split("?")[0] == "/": self.path = "/index.php" + self.path[1:]
        return super().do_GET()
    def do_POST(self):  # el formulario no se envía en local
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
        self.wfile.write("<p style='font-family:sans-serif'>Vista previa: en el servidor real el formulario se envía con assets/php/enviar.php.</p>".encode())

carpeta = pathlib.Path(__file__).parent / "sitio"
http.server.ThreadingHTTPServer(("127.0.0.1", 8791), functools.partial(H, directory=str(carpeta))).serve_forever()
