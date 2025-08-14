from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class ChatState:
    username: str = "user"
    messages: list = field(default_factory=list)

    def append_message(self, role: str, content: str):

        self.messages.append({"role": role, "content": content, "ts": datetime.now()})

    def last_message(self):

        if self.messages:
            return self.messages[-1]
        return None
