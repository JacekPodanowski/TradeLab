"""What a service does when it has nothing to do (T-99): give memory back and look less often."""
import ctypes
import gc


def release_memory() -> None:
    """Collect garbage and hand freed heap pages back to the OS (glibc's malloc_trim; a no-op elsewhere)."""
    gc.collect()
    try:
        ctypes.CDLL("libc.so.6").malloc_trim(0)
    except (OSError, AttributeError):
        pass


def idle_wait(poll_s: float, until_next_s: float, cap_s: float = 300.0) -> float:
    """How long an idle loop sleeps: its normal poll, stretched to the next scheduled moment, at most `cap_s`."""
    return max(poll_s, min(cap_s, until_next_s))
