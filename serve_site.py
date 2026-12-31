#!/usr/bin/env python3
"""Serve the repo root (so the site's ../ links to the paper/data resolve)
and send `/` to the interactive site. Usage: python3 serve_site.py [port]"""
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler


class Handler(SimpleHTTPRequestHandler):
    def send_head(self):
        if self.path in ("/", "/index.html", ""):
            self.path = "/big-website/"
        return super().send_head()

    def log_message(self, fmt, *args):  # keep logs short
        sys.stderr.write("[site] %s\n" % (fmt % args))


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
