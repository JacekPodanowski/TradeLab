# VPS errors, last 24h
Written 2026-10-13 00:42 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

2 group(s), 2 error(s) in total.

## 1. tradelab-research · 1× · first 2026-10-12 01:36:30 UTC · last 2026-10-12 01:36:30 UTC
```text
    self._send(500, f"{type(e).__name__}: {e}"[:300].encode(), "text/plain")
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/research/remote.py", line 294, in _send
    self.end_headers()
    ~~~~~~~~~~~~~~~~^^
  File "/usr/local/lib/python3.13/http/server.py", line 553, in end_headers
    self.flush_headers()
    ~~~~~~~~~~~~~~~~~~^^
  File "/usr/local/lib/python3.13/http/server.py", line 557, in flush_headers
    self.wfile.write(b"".join(self._headers_buffer))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/socketserver.py", line 845, in write
    self._sock.sendall(b)
    ~~~~~~~~~~~~~~~~~~^^^
BrokenPipeError: [Errno 32] Broken pipe
```

## 2. tradelab-research · 1× · first 2026-10-12 01:36:30 UTC · last 2026-10-12 01:36:30 UTC
```text
2026-10-12 01:36:30,745 ERROR <hidden>.research: helper link /helper/bars: [Errno 104] Connection reset by peer
    self._send(200, pickle.dumps(out))
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/research/remote.py", line 294, in _send
    self.end_headers()
    ~~~~~~~~~~~~~~~~^^
  File "/usr/local/lib/python3.13/http/server.py", line 553, in end_headers
    self.flush_headers()
    ~~~~~~~~~~~~~~~~~~^^
  File "/usr/local/lib/python3.13/http/server.py", line 557, in flush_headers
    self.wfile.write(b"".join(self._headers_buffer))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/socketserver.py", line 845, in write
    self._sock.sendall(b)
    ~~~~~~~~~~~~~~~~~~^^^
ConnectionResetError: [Errno 104] Connection reset by peer
```
