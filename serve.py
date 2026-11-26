#!/usr/bin/env python3
"""Máy chủ nhỏ có hỗ trợ HTTP Range (cần cho âm thanh trên iPhone/Safari).
Chạy:  python3 serve.py        rồi mở http://<IP-máy-tính>:8000 trên điện thoại."""
import os, re, socket, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

class H(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Accept-Ranges', 'bytes')
        super().end_headers()
    def send_head(self):
        rng = self.headers.get('Range')
        path = self.translate_path(self.path)
        m = re.match(r'bytes=(\d*)-(\d*)$', rng or '')
        if not m or not os.path.isfile(path):
            return super().send_head()
        size = os.path.getsize(path)
        s, e = m.groups()
        if s == '':
            start, end = max(0, size - int(e or 0)), size - 1
        else:
            start, end = int(s), (int(e) if e else size - 1)
        end = min(end, size - 1)
        if start > end or start >= size:
            self.send_response(416); self.send_header('Content-Range', f'bytes */{size}'); self.end_headers(); return None
        f = open(path, 'rb'); f.seek(start)
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.send_header('Content-Length', str(end - start + 1))
        self.end_headers()
        self._range = (start, end)
        return f
    def copyfile(self, source, outputfile):
        r = getattr(self, '_range', None)
        if not r:
            return super().copyfile(source, outputfile)
        left = r[1] - r[0] + 1
        while left > 0:
            buf = source.read(min(65536, left))
            if not buf: break
            outputfile.write(buf); left -= len(buf)
        self._range = None

if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    try:
        ip = socket.gethostbyname(socket.gethostname())
    except Exception:
        ip = '<IP-máy-tính>'
    print(f'Mở trên máy tính: http://localhost:{port}\nMở trên điện thoại (cùng Wi-Fi): http://{ip}:{port}\nNhấn Ctrl+C để dừng.')
    ThreadingHTTPServer(('', port), H).serve_forever()
