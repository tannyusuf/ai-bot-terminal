# app.py (pseudocode)


from core.ai import AIError, chat_sync, to_ollama_messages
from core.io import Console
from core.router import CommandRouter
from core.state import ChatState
from features.exit_cmd import exit_handle
from features.help_cmd import help_handle
from features.log_cmd import log_handle
from features.username_cmd import change_handle, show_handle

# from features.help_cmd import handle as help_handle

# ... diğer handler importları


MODEL = "llama3.2:3b"


def generate_response(state: ChatState) -> str:
    # State'teki geçmişi Ollama formatına çevir
    messages = to_ollama_messages(
        state.messages, system_text="You are a helpful AI assistant."
    )

    try:
        return chat_sync(MODEL, messages)
    except AIError as e:
        return f"[AI Error] {e}"


def main():

    name = input("Kullanıcı adını gir : ").strip()
    state = ChatState(username=name)
    commands = ["/help", "/exit", "/log", "--username", "--change_username"]

    console = Console(commands=commands)
    router = CommandRouter()
    router.register("/help", help_handle)
    router.register("/log", log_handle)
    router.register("--username", show_handle)
    router.register("--change_username", change_handle)
    router.register("/exit", exit_handle)

    # ... diğer register'lar
    router.add_alias(":q", "/exit")
    router.add_alias("exit", "/exit")
    router.add_alias("help", "/help")

    console.print_sys("Yardım: /help — Çıkış: /exit veya :q")

    while True:
        try:
            line = console.read_line(state.username).strip()
        except (KeyboardInterrupt, EOFError):
            # /exit’in yaptığıyla tutarlı davran
            # örn. exit_handler(state, console, [])
            break

        if not line:
            continue

        if router.dispatch(line, state, console):
            continue

        state.append_message("user", line)

        # Loading animasyonunu başlat
        console.start_loading("Llama düşünüyor")

        try:
            reply = generate_response(state)
        finally:
            # Loading animasyonunu durdur
            console.stop_loading()

        state.append_message("bot", reply)
        console.print_bot(reply)


if __name__ == "__main__":
    main()
