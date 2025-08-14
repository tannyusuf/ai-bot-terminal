import sys
import threading
import time

from prompt_toolkit import PromptSession
from prompt_toolkit.completion import WordCompleter
from prompt_toolkit.history import InMemoryHistory


class LoadingAnimation:
    def __init__(self, message="Düşünüyor"):
        self.message = message
        self.running = False
        self.thread = None
        self.chars = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]

    def _animate(self):
        i = 0
        while self.running:
            sys.stdout.write(f"\r{self.chars[i]} {self.message}...")
            sys.stdout.flush()
            i = (i + 1) % len(self.chars)
            time.sleep(0.1)
        # Animasyonu temizle
        sys.stdout.write("\r" + " " * (len(self.message) + 10) + "\r")
        sys.stdout.flush()

    def start(self):
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self._animate, daemon=True)
            self.thread.start()

    def stop(self):
        if self.running:
            self.running = False
            if self.thread:
                self.thread.join()


class Console:

    def __init__(self, commands: list[str]):
        self.history = InMemoryHistory()
        self.session = PromptSession(history=self.history)
        self.completer = WordCompleter(commands, ignore_case=True)
        self.loading_animation = None

    def start_loading(self, message="AI düşünüyor"):
        """Loading animasyonunu başlat"""
        if self.loading_animation:
            self.loading_animation.stop()
        self.loading_animation = LoadingAnimation(message)
        self.loading_animation.start()

    def stop_loading(self):
        """Loading animasyonunu durdur"""
        if self.loading_animation:
            self.loading_animation.stop()
            self.loading_animation = None

    def read_line(self, username: str) -> str:
        prompt_text = f"{username} > "
        return self.session.prompt(prompt_text, completer=self.completer)

    def print_user(self, text: str):
        print(f"You > {text}")

    def print_bot(self, text: str):
        print(f"Bot > {text}")

    def print_sys(self, text: str):
        print(f"System > {text}")
