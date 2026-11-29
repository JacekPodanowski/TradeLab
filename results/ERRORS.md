# VPS errors, last 24h
Written 2026-11-29 22:07 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

1 group(s), 52 error(s) in total.

## 1. tradelab-lab-sync · 52× · first 2026-11-28 22:11:35 UTC · last 2026-11-29 21:42:36 UTC
```text
2026-11-29 21:42:36,994 ERROR <hidden>.lab: lab-sync tick: [Errno 11] Resource temporarily unavailable
                        gid, gids, uid, umask,
                        ^^^^^^^^^^^^^^^^^^^^^^
                        start_new_session, process_group)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/subprocess.py", line 1922, in _execute_child
    self.pid = _fork_exec(
               ~~~~~~~~~~^
            args, executable_list,
            ^^^^^^^^^^^^^^^^^^^^^^
    ...<6 lines>...
            process_group, gid, gids, uid, umask,
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            preexec_fn, _USE_VFORK)
            ^^^^^^^^^^^^^^^^^^^^^^^
BlockingIOError: [Errno 11] Resource temporarily unavailable
```
