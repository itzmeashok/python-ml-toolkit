import argparse
import asyncio
import time
import httpx

from llm_client.client import OllamaClient
from llm_client.async_client import AsyncOllamaClient
from llm_client.constants import DEFAULT_MODEL

AVAILABLE_MODELS = [DEFAULT_MODEL]
DEFAULT_SYSTEM_PROMPT = "You are a professor."
DEFAULT_TEMPERATURE = 0.7
ASYNC_MODE = 'async'
SYNC_MODE = 'sync'

def run_sync(prompts: list[str], model: str, system_prompt: str, temperature: float) -> None:
    total_number_of_prompts = len(prompts)
    client = OllamaClient(model=model)
    total_start = time.perf_counter()

    for i, prompt in enumerate(prompts, 1):
        start = time.perf_counter()
        result = client.chat(
            system_prompt=system_prompt, 
            user_prompt=prompt,
            temperature=temperature)
        elapsed = time.perf_counter() - start
        print(f"--- [{i}/{total_number_of_prompts}] {prompt} -- ({elapsed:.2f}s)")
        print(result)
        print()

    total_elapsed = time.perf_counter() - total_start
    print(f"Sync: {total_number_of_prompts} requests in {total_elapsed:.2f}s")

async def run_async(prompts: list[str], model: str, system_prompt: str, temperature: float) -> None:
    total_number_of_prompts = len(prompts)
    client = AsyncOllamaClient(model=model)
    total_start = time.perf_counter()
    results = await asyncio.gather(
        *[client.chat(
            system_prompt=system_prompt,
            user_prompt=prompt,
            temperature=temperature
        ) for prompt in prompts]
    )
    total_elapsed = time.perf_counter() - total_start

    for i, (prompt, result) in enumerate(zip(prompts, results), 1):
        print(f"--- [{i}/{total_number_of_prompts}] {prompt} ---")
        print(result)
        print()

    print(f"Async: {total_number_of_prompts} requests in {total_elapsed:.2f}s")
    

def main() -> None:
    parser = argparse.ArgumentParser(
        prog="llm cli client",
        description="chat with local llm client"
    )

    parser.add_argument('--model', '-m', help=f'Choose among the available models: {AVAILABLE_MODELS}', default=DEFAULT_MODEL, choices=AVAILABLE_MODELS)
    parser.add_argument('--system_prompt', '-s', help=f'System prompt for the model', default=DEFAULT_SYSTEM_PROMPT)
    parser.add_argument('--temperature', '-t', help=f'temperature for the model', default=DEFAULT_TEMPERATURE, type=float)
    parser.add_argument('--mode', choices=[SYNC_MODE, ASYNC_MODE], default=SYNC_MODE)
    parser.add_argument('prompts', nargs='+', help="one or more user prompt(s)")
    args = parser.parse_args()

    if args.mode == SYNC_MODE:
        run_sync(args.prompts, args.model, args.system_prompt, args.temperature)
    else:
        asyncio.run(run_async(args.prompts, args.model, args.system_prompt, args.temperature))

if __name__ == "__main__":
    main()

