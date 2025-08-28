from collections import deque
from typing import Deque, List, Tuple

class ChatBufferMemory:
    """Rolling memory for last k turns."""
    def __init__(self, k: int = 6):
        self.buf: Deque[Tuple[str, str]] = deque(maxlen=k)

    def add(self, user: str, assistant: str) -> None:
        self.buf.append((user, assistant))

    def as_text(self) -> str:
        parts: List[str] = []
        for u, a in self.buf:
            parts.append(f"User: {u}\nAssistant: {a}")
        return "\n\n".join(parts)
