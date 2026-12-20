from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent / 'public'

class Site(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def send_head(self):
        path = Path(self.translate_path(self.path))
        if path.is_dir():
            route = self.path.split('?')[0]
            if route.endswith('/') and route != '/':
                self.send_response(302)
                self.send_header('Location', route.rstrip('/').split('/')[-1] and '../'+route.rstrip('/').split('/')[-1] or '/')
                self.end_headers()
                return
            self.path = route.rstrip('/') + '/index.html'
        return super().send_head()

if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', int(os.getenv('PORT', '8731'))), Site).serve_forever()
