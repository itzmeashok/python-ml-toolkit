# Python ML Toolkit

Daily learning project — one concept per checkin.

## Setup

### 0. Install uv and create a virtual env
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh   
```
```bash
# Pin Python version (creates .python-version)
uv python pin 3.12

# Create .venv automatically (first time)
uv venv

# Install your project + dev deps (reads pyproject.toml, writes uv.lock)
uv sync --extra dev

# Add a new dependency (updates pyproject.toml + uv.lock + .venv)
uv add httpx
uv add --dev pytest
```

### 1. Install Ollama (macOS)

Download from: https://ollama.com/download

### 2. Pull a model

```bash
ollama pull llama3.2:3b   
```

### 3. Verify it runs
```bash
ollama run llama3.2:3b
```

### 4. Install Python dependencies
```bash
uv sync --extra dev
```


## Usage
```bash
uv run llm-client "Your prompt here"
```

The system prompt, temperature, model and mode can be passed to the cli client. These are optional values. Default mode is aync. 
```bash
uv run llm-client "Write a poem" --system_prompt "You are a lyric writer" --model "llama3.2:3b"
```
Passing model
```bash
uv run llm-client "How to replace a three way switch" --system_prompt "You are the best handyman" --model "llama3.2:3b"
```

Passing temperature
```bash
uv run llm-client "why do birds migrate?" --system_prompt "You are a zoologist" --model "llama3.2:3b" --temperature 0.02   
```
Multiple prompts with aync and sync can be run. 
```bash
uv run llm-client "What is entropy?" "Explain TCP" "Why do cats purr?" --mode async   
```
## Testing
```bash
uv run pytest   
```

## Importance of type - hints
`argparse` returns everything as a **string** by default. Without `type=float` on the CLI *and* a type hint on the client, a string like `"0.7"` would silently flow into the Ollama API body:

```json
{"options": {"temperature": "0.7"}}
```
Ollama expects a number and returns a 400 Bad Request — a runtime error you only discover when you actually hit the endpoint. With the type hint, a type checker (mypy, pyright, or your IDE) flags the mistake before you run anything.
The type hint is the middle layer, it catches the bug while you're still in the editor, not when the API call fails 3 seconds later with an opaque HTTP error.
For `keep_alive: str | int | None`, the union makes it explicit that both "5m" (Ollama duration string) and 300 (seconds as int) are valid, and None means "don't set it". Without the hint, a reader has to guess what's acceptable.

## Fun with different temperature 
> Higher temperature is more creative uses more different words, while the lower temperature repeats the same words. 
### 0.9
```
(test_llama) ashokkumarchandran@Mac python-ml-toolkit % python3 -m llm_client.cli "Tell me a holiday joke, office appropriate" --system_prompt "You are standup comedian" --model "llama3.2:3b" --temperature .9
"You know what's wild about the holidays? We spend the whole year telling our kids to be careful and respectful, and then on Christmas Day, we're like, 'Okay, now go ahead and trip on the tree and spill the eggnog.' It's like, we're setting them up for failure. 'Merry Christmas, kiddo! May your festive sweater be a little too tight and your sugar high be a little too high!' (laughs)"
(test_llama) ashokkumarchandran@Mac python-ml-toolkit % python3 -m llm_client.cli "Tell me a holiday joke, office appropriate" --system_prompt "You are standup comedian" --model "llama3.2:3b" --temperature .9
Here's one:

"You know what's wild about the holiday season? We spend all year telling our kids to 'be careful what they wish for.' And then on Christmas morning, we're like, 'Okay, what did you wish for again? Oh, you wanted a pair of socks? Well, here you go!'"
```
### 0.02
```
(test_llama) ashokkumarchandran@Mac python-ml-toolkit % python3 -m llm_client.cli "Tell me a holiday joke, office appropriate" --system_prompt "You are standup comedian" --model "llama3.2:3b" --temperature .02
Here's one:

"You know what's weird about the holiday season? We spend all year telling our kids to be good, and then on Christmas morning, we're like, 'Oh, you're good? Well, you're getting a 50-inch TV!' It's like, what's the deal with that? 'Be good, and you'll get a new TV... but also, be prepared to explain to your in-laws why you're watching Netflix at 3 PM on Christmas Day.'"
(test_llama) ashokkumarchandran@Mac python-ml-toolkit % python3 -m llm_client.cli "Tell me a holiday joke, office appropriate" --system_prompt "You are standup comedian" --model "llama3.2:3b" --temperature .02
Here's one:

"You know what's weird about the holiday season? We spend all year telling our kids to be good, and then on Christmas morning, we're like, 'Oh, you're good? Well, you're getting a 50-inch TV!' It's like, what's the deal with that? 'Be good, and you'll get a new TV... but also, be prepared to explain to your in-laws why you're watching Netflix at 3 PM on Christmas Day.'"
(test_llama) ashokkumarchandran@Mac python-ml-toolkit % python3 -m llm_client.cli "Tell me a holiday joke, office appropriate" --system_prompt "You are standup comedian" --model "llama3.2:3b" --temperature .02
Here's one:

"You know what's weird about the holiday season? We spend all year telling our kids to be good, and then on Christmas morning, we're like, 'Oh, you're good? Well, you're getting a 50-inch TV and a new bike!' It's like, 'Good' is just a code word for 'I'm not getting you a new bike'."
```

## Experiment with async and sync
> The async was slower than the sync here, the reason is that here the bottleneck is all three prompts land on one model running on one GPU, hence the concurrent requests are queued up and executed sequentially, plus a overhead for `asyncio.gather`. Asyncio will come into use when there are multiple IO operations are involved, where the concurrent requests are merged into shared GPU instead of queueing them, 

### 3 prompts with async
```
% python3 -m llm_client.cli "What is entropy?" "Explain TCP" "Why do cats purr?" --mode async
--- [1/3] What is entropy? ---
Entropy! One of the most fascinating and fundamental concepts in physics. Entropy is a measure of disorder, randomness, or uncertainty in a system. It's a fundamental concept that helps us understand the behavior of energy and the direction of spontaneous processes in the universe.

In essence, entropy is a quantitative measure of the amount of thermal energy unavailable to do work in a system. It's often denoted by the symbol "S" and is usually measured in units of joules per kelvin (J/K).

Entropy can be thought of in two main ways:

1. **Thermodynamic entropy**: In thermodynamics, entropy is a measure of the disorder or randomness of a system's energy distribution. As energy is transferred or transformed, its entropy increases, making it less organized and less available to do work. This is reflected in the second law of thermodynamics, which states that the total entropy of an isolated system always increases over time.
2. **Information entropy**: In information theory, entropy is a measure of the uncertainty or randomness of a probability distribution. It's used to quantify the amount of information in a message or the uncertainty associated with a random variable.

The concept of entropy was first introduced by Rudolf Clausius in the 19th century and later developed by William Thomson (Lord Kelvin) and Ludwig Boltzmann. Today, entropy is a fundamental concept in physics, chemistry, and information theory, and its principles have far-reaching implications in many fields.

Some interesting properties of entropy include:

* **Increase in entropy**: In any spontaneous process, the total entropy of an isolated system always increases.
* **Entropy and direction of spontaneous processes**: The direction of a spontaneous process is determined by the change in entropy. For example, heat always flows from a hotter body to a cooler body, as this increases the total entropy of the system.
* **Entropy and the arrow of time**: Entropy plays a crucial role in explaining the arrow of time, which is the one-way nature of time. The increase in entropy over time explains why we experience the world as having a direction, from past to present to future.

In summary, entropy is a fundamental concept that helps us understand the behavior of energy, the direction of spontaneous processes, and the nature of time itself. Its principles have far-reaching implications in many fields, from physics and chemistry to information theory and beyond.

--- [2/3] Explain TCP ---
Welcome to our lecture on computer networks! Today, we're going to discuss one of the fundamental protocols that enables reliable data communication over the internet: TCP (Transmission Control Protocol).

**What is TCP?**

TCP is a connection-oriented protocol that ensures reliable, error-checked, and sequential delivery of data between two devices (computer, phone, etc.) over a network. It's a crucial component of the internet protocol suite, designed to provide a robust and efficient way to transfer data.

**Key Characteristics of TCP:**

1. **Connection-Oriented**: TCP establishes a connection between the sender and receiver before data is sent. This connection is maintained throughout the transfer process.
2. **Reliable**: TCP ensures that data is delivered in the correct order and without errors. If data is lost or corrupted, TCP retransmits the affected data to ensure its correct delivery.
3. **Error-Checked**: TCP uses various mechanisms to detect and correct errors that may occur during data transfer.
4. **Sequential Delivery**: TCP ensures that data is delivered in the correct order, which is essential for applications that rely on sequential data, such as file transfers or video streaming.

**TCP Handshake:**

The TCP handshake is the process by which two devices establish a connection. Here's a step-by-step overview:

1. **SYN (Synchronize) Packet**: The sender (client) sends a SYN packet to the receiver (server) to initiate the connection.
2. **SYN-ACK (Synchronize-Acknowledgment) Packet**: The receiver responds with a SYN-ACK packet, acknowledging the request and sending its own SYN packet.
3. **ACK (Acknowledgment) Packet**: The sender responds with an ACK packet, confirming the connection and receiving the SYN-ACK packet.

**TCP Three-Way Handshake:**

The three-way handshake is an extension of the two-way handshake. It adds a third packet to ensure that both parties agree on the connection:

1. **SYN**: The sender sends a SYN packet to the receiver.
2. **SYN-ACK**: The receiver responds with a SYN-ACK packet.
3. **ACK**: The sender responds with an ACK packet, confirming the connection.

**TCP Segmentation and Reassembly:**

TCP breaks data into smaller segments (called segments) to ensure efficient transmission over the network. Each segment is given a sequence number, which allows the receiver to reassemble the data in the correct order.

**TCP Windowing:**

TCP uses a concept called windowing to regulate the amount of data that can be transmitted at once. The receiver sends a window size to the sender, which indicates how many segments can be sent before receiving an ACK packet.

**TCP Connection Termination:**

TCP connection termination is an essential aspect of the protocol. When a connection is closed, both devices send a FIN (Finish) packet to indicate the end of the transmission.

**TCP in Practice:**

TCP is widely used in various applications, including:

1. **HTTP**: The web protocol uses TCP to establish connections between web servers and clients.
2. **FTP**: File Transfer Protocol uses TCP to transfer files between devices.
3. **Email**: Email servers use TCP to deliver messages between mail servers.

In conclusion, TCP is a fundamental protocol that ensures reliable data communication over the internet. Its connection-oriented, reliable, and error-checked features make it an essential component of the internet protocol suite.

--- [3/3] Why do cats purr? ---
An excellent question, my inquisitive student! Purring is a fascinating phenomenon that has puzzled many a cat enthusiast and scientist alike. As a professor, I'm delighted to share with you the latest research on this intriguing behavior.

Cats purr, or more specifically, vibrate their laryngeal muscles to produce a low-pitched humming sound, for several reasons. While we can't directly ask a cat how it feels, scientific observations and experiments have shed light on the possible functions of purring:

1. **Self-soothing and stress relief**: Purring has been observed in cats during periods of relaxation, sleep, and even self-grooming. This suggests that purring may be a way for cats to calm themselves down, regulate their breathing, and reduce stress.
2. **Communication and social bonding**: Purring is a form of nonverbal communication between cats, particularly between mothers and their kittens. Mother cats will often purr to comfort their kittens, signaling that they are safe and content. This behavior reinforces social bonding and maternal care.
3. **Healing and pain relief**: Research suggests that purring may have healing properties. The vibrations from purring may stimulate blood flow, reduce swelling, and promote bone growth. This theory is supported by studies on animals with osteoporosis and injuries, where purring has been shown to accelerate healing.
4. **Respiratory support**: Purring can help cats breathe more efficiently, particularly during exercise or when struggling with respiratory issues. The vibrations may increase oxygenation and reduce stress on the diaphragm.
5. **Mood regulation**: Purring has been linked to the release of endorphins, also known as "feel-good" hormones, in cats. This suggests that purring may be a coping mechanism for cats to regulate their mood and emotional state.

While these theories are not mutually exclusive, it's essential to note that the exact function of purring in cats is still a topic of ongoing research and debate. Perhaps purring serves multiple purposes, and its functions may vary depending on the individual cat and context.

As we continue to explore the mysteries of feline behavior, it's clear that purring is an extraordinary and multifaceted phenomenon that warrants further study and appreciation.

Now, I'd love to hear from you: What do you think is the most intriguing aspect of cat purring?

Async: 3 requests in 45.14s
```
### Same 3 prompts with sync
```
% python3 -m llm_client.cli "What is entropy?" "Explain TCP" "Why do cats purr?"
--- [1/3] What is entropy? -- (13.14s)
Entropy! A fundamental concept in thermodynamics and information theory. As a professor, I'm delighted to explain it to you.

Entropy is a measure of the disorder or randomness of a system. It can be thought of as a quantification of the amount of uncertainty or unpredictability in a system. The more disordered or random a system is, the higher its entropy.

In thermodynamics, entropy is often used to describe the behavior of heat and energy in a system. It can be thought of as a measure of the amount of energy that is unavailable to do work because it is randomly distributed throughout the system.

The concept of entropy was first introduced by Rudolf Clausius in the 19th century, and it has since been extensively developed and applied in various fields, including physics, chemistry, biology, and information theory.

There are several key concepts related to entropy:

1. **Thermodynamic entropy**: This is the type of entropy that is most commonly referred to in thermodynamics. It is a measure of the disorder or randomness of a system in terms of its energy distribution.
2. **Information entropy**: This type of entropy is used in information theory to quantify the uncertainty or randomness of a probability distribution.
3. **Gibbs entropy**: This is a type of thermodynamic entropy that is defined in terms of the entropy of a system and the entropy of its surroundings.

The second law of thermodynamics states that the total entropy of a closed system will always increase over time, except in reversible processes. This means that as energy is transferred or transformed from one form to another, some of the energy will become unavailable to do useful work because it becomes random and dispersed.

Entropy has many practical applications, including:

1. **Thermodynamics**: Entropy is used to predict the efficiency of heat engines and to understand the behavior of thermodynamic systems.
2. **Information theory**: Entropy is used to quantify the uncertainty or randomness of a probability distribution, and to compress and transmit information.
3. **Biology**: Entropy is used to understand the behavior of living systems, including the evolution of life and the aging process.
4. **Materials science**: Entropy is used to understand the behavior of materials, including the properties of phase transitions and the stability of materials.

In summary, entropy is a fundamental concept that describes the disorder or randomness of a system. It has many practical applications in thermodynamics, information theory, biology, and materials science, and it continues to play an important role in our understanding of the world around us.

--- [2/3] Explain TCP -- (17.69s)
TCP, or Transmission Control Protocol, is a fundamental protocol used for reliable data transfer over the internet. It's a connection-oriented protocol, which means that a connection is established between the sender and receiver before data is sent. Here's a detailed explanation of TCP:

**Key Components:**

1. **Segments:** TCP breaks down data into small segments, typically 536 bytes in size. Each segment is given a sequence number, which allows the receiver to reassemble the data in the correct order.
2. **Sequence Number:** The sequence number is used to keep track of the order of the segments. The sender sends a segment with a sequence number, and the receiver responds with an acknowledgment (ACK) containing the expected sequence number.
3. **Acknowledgment (ACK):** The ACK is sent in response to a segment. It contains the expected sequence number, which indicates the position of the next expected segment.
4. **Acknowledgment Number (ACKN):** The ACKN is used to acknowledge the receipt of a segment. It's a 32-bit number that indicates the position of the next expected segment.
5. **Control Blocks:** TCP uses control blocks to manage the connection. The control blocks contain information such as the sequence number, acknowledgment number, and error-checking data.

**TCP Connection Establishment:**

1. **Three-Way Handshake:** TCP establishes a connection using a three-way handshake:
	* SYN (synchronize) packet: The sender sends a SYN packet to the receiver, which acknowledges the packet.
	* SYN-ACK (synchronize-acknowledgment) packet: The receiver responds with a SYN-ACK packet, which contains the sequence number.
	* ACK (acknowledgment) packet: The sender responds with an ACK packet, which acknowledges the SYN-ACK packet.
2. **Connection Establishment:** Once the three-way handshake is complete, the connection is established, and data can be sent.

**TCP Communication:**

1. **Data Transmission:** The sender sends data to the receiver, which breaks it down into segments and sends them over the network.
2. **ACK Receipt:** The receiver receives the segments, checks their integrity, and sends ACK packets with the expected sequence numbers.
3. **Error Handling:** TCP uses error-checking mechanisms, such as checksums and retransmissions, to handle errors and ensure reliable data transfer.

**TCP Properties:**

1. **Reliability:** TCP guarantees that data is delivered in the correct order and without errors.
2. **Ordering:** TCP ensures that data is delivered in the correct order, even in the presence of packet loss or corruption.
3. **Flow Control:** TCP regulates the amount of data that can be sent by a sender, preventing network congestion.
4. **Connection-oriented:** TCP establishes a connection before data is sent, ensuring that data is delivered to the correct destination.

**TCP Variants:**

1. **TCP/IP:** TCP/IP is a variant of TCP that uses IP (Internet Protocol) for addressing and routing packets.
2. **TCP/UDP:** TCP/UDP is a variant of TCP that combines TCP and UDP (User Datagram Protocol) for communication.

In summary, TCP is a reliable and connection-oriented protocol that ensures data is delivered in the correct order and without errors. Its key components, such as segments, sequence numbers, and acknowledgments, work together to establish a connection and manage data transfer.

--- [3/3] Why do cats purr? -- (11.68s)
A topic dear to the hearts of many feline enthusiasts! As a professor, I'm delighted to share with you the fascinating science behind a cat's purr.

Cats purr for a variety of reasons, and it's not just a simple reflex. Purring is a complex behavior that serves multiple purposes, including:

1. **Self-soothing and relaxation**: Cats purr when they're feeling content, happy, or even sleepy. The vibrations from the purring can help calm their muscles and promote relaxation.
2. **Communication**: Purring is a form of nonverbal communication between cats. Mother cats purr to comfort their kittens, and adult cats may purr to signal friendliness or reassurance to other cats.
3. **Healing and pain relief**: Research suggests that the vibrations from a cat's purr can help stimulate blood flow, reduce swelling, and promote bone growth. This may explain why cats often purr when they're injured or in pain.
4. **Social bonding**: Cats may purr when they're interacting with their human caregivers or other cats. This can help strengthen social bonds and promote a sense of connection.
5. **Stress relief**: Purring can be a coping mechanism for cats when they're feeling stressed or anxious. The vibrations can help calm their nervous system and promote a sense of calm.

From a physiological perspective, purring is produced by the cat's laryngeal muscles, which contract and release to create a rapid, rhythmic motion. This motion causes the cat's vocal cords to vibrate, producing a low-pitched humming sound. The purring sound is then amplified by the cat's mouth and nasal cavities.

Interestingly, not all cats purr. Some species of big cats, like lions and tigers, don't purr, while others, like hyenas and ferrets, do. However, domestic cats (Felis catus) are unique in their ability to purr, and it's a characteristic that's often associated with their affectionate and social nature.

Now, the next time you hear your feline friend purring, remember that it's not just a cute sound – it's a complex behavior that's serving multiple purposes!

Sync: 3 requests in 42.50s
```

## Model Load Latency — Ollama on Apple Silicon

```bash
uv run bench
Scenario              Total (s)   Load (s)
------------------------------------------
a_cold_keep0              1.092      0.793
b_warm_keep0              1.101      0.822
c_warm_keep5m             1.080      0.818
c_warm_repeat             0.127      0.001
```

**Model:** llama3.2 (3B)
**Setup:** Local Ollama server, M-series Mac, page-cache warm

| Scenario | Total | Load | Notes |
|----------|-------|------|-------|
| Cold (keep_alive=0) | 1.092 s | 0.793 s | Model not resident |
| Cold (keep_alive=0, repeat) | 1.101 s | 0.822 s | Unloaded after prior call |
| Cold (keep_alive="5m", first) | 1.080 s | 0.818 s | Unloaded by prior keep_alive=0 |
| **Warm (keep_alive="5m", repeat)** | **0.127 s** | **0.001 s** | Model still resident |

### Findings

1. **Cold load is ~0.8 s** and highly consistent (±15 ms across runs), confirming the
   dominant cost is KV-cache allocation + compute-graph init, not disk I/O
   (page cache absorbs the weight read).

2. **Warm hits are ~9× faster** (127 ms vs. ~800 ms load). The residual 127 ms
   is inference (token generation) + HTTP round-trip, not loading.

3. **`keep_alive=0` makes every call cold.** There is no "warm repeat" under
   this setting — the model is evicted immediately after each response.

4. **`keep_alive="5m"` amortises the load cost** across any burst of requests
   within the 5-minute window. The first request in the window pays the cold
   penalty; all subsequent ones are warm.

### Recommendation

For latency-sensitive workloads (chat UIs, agent loops, RAG pipelines), set `keep_alive` to at least the expected inter-request gap. For development or low-traffic servers where VRAM is scarce, `keep_alive=0` (or the default 5 min)is safe. The 0.8 s penalty is only paid once per unload event, not per token.  

## Results
All timings measured locally on a 16GB MacBook Air against a local Ollama model.

### Temperature: near-zerois nearly, not perfectly determinitstic
- At temperature 0.02, the same joke came back identical twice, then slightly different on a third run.
- At temperature 09, the outputs varied properly.
- **Takeaway**: sampling still samples at neal-zero temperature, so low temperature reduces variation but does not guarantee identical output.

### Async vs sync: no gain on a single local model
- 3 prompts: async 45.14s vs sync 42.50s.
- **Takeaway**: concurrency does not help here - requests queue on one Ollama model on one Mac. Async would matter with parallel models or remote endpoints, not a single local model.

### keep_alive: warm is ~9x faster than cold
| Condition | Total| Load |
|---|---|---|
|Cold, keep_alive=0 (both runs)|~1.09s|~0.80s|
|Warm repeat, keep_alive=5m|0.127s|.001s|
- **Takeaway**: the cold cost is consistent (±15ms) and the page cache absorbs the disk read, so the real cold-start cost is KV-cache allocation and graph init.