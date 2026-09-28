Bridge files copied unchanged from github.com/marlonsc/mt5-docker at commit 1f7d1f811e3a7df4e0ad06c6049b419170ef25dd
(docker/container/metatrader). MIT License - see LICENSE.md. They must stay in sync with the
mt5linux client pinned in docker/tests.Dockerfile (commit 6e84912), which speaks the same gRPC protocol.

TradeLab patches (keep when updating):
- bridge.py Shutdown(): ignored instead of calling mt5.shutdown(). The terminal session is shared by
  all clients; one client (e.g. a test) calling shutdown() disconnected it for everyone and left the
  bridge hanging.
