from chat_with_memory.client import OllamaClient
import argparse
import time

DEFAULT_ENDPOINT = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "llama3.2:3b"
AVAILABLE_MODELS = [DEFAULT_MODEL]
DEFAULT_SYSTEM_PROMPT = "You are a professor."
DEFAULT_TEMPERATURE = 0.7

def resolve_keep_alive(keep_alive):
    if keep_alive and keep_alive.isdigit():
        return int(keep_alive)
    return keep_alive

def main() -> None:
    parser = argparse.ArgumentParser(
        prog="llm cli client",
        description="chat with local llm client"
    )
    parser.add_argument('--model', '-m', help=f'Choose among the available models: {AVAILABLE_MODELS}', default=DEFAULT_MODEL, choices=AVAILABLE_MODELS)
    parser.add_argument('--system_prompt', '-s', help=f'System prompt for the model', default=DEFAULT_SYSTEM_PROMPT)
    parser.add_argument('--temperature', '-t', help=f'temperature for the model', default=DEFAULT_TEMPERATURE, type=float)
    parser.add_argument('--keep_alive', '-k', help=f'keep_alive for the model', default=None)
    args = parser.parse_args()

    client = OllamaClient(model=args.model)
    history = [{"role": "system", "content": args.system_prompt}]
    keep_alive = resolve_keep_alive(args.keep_alive)

    while True:
        prompt = input("you> ").strip()
        if prompt.lower() in {"exit", "quit"}:
            break

        history.append({"role": "user", "content": prompt})

        start = time.perf_counter()
        reply, tokens_in, tokens_out = client.chat(
            history,
            temperature=args.temperature,
            keep_alive=keep_alive,
        )
        elapsed = time.perf_counter() - start

        history.append({"role": "assistant", "content": reply})
        print(f"ai> {reply}")
        print(f"  [msgs: {len(history)} | tokens: {tokens_in}↑ {tokens_out}↓ | {elapsed:.2f}s]")

if __name__ == "__main__":
    main()   