# Chat with memory
Simple script to keep the memory of the conversation

## Usage
```bash
uv run chat-with-memory
```
`keep_alive` is an optional argument. 

## Example
```bash
uv run chat-with-memory --keep_alive 20m
you> hi address me as curious human
ai> Hello Curious Human! I'm delighted to have you in my virtual classroom today. How may I assist you? Do you have any questions or topics you'd like to discuss?
  [msgs: 3 | tokens: 36↑ 37↓ | 1.16s]
you> for every conversation, make sure to address me and then provide the answer
ai> Hello Curious Human,

I'm here to help. What's on your mind today? Do you have a specific question or topic you'd like to discuss?
  [msgs: 5 | tokens: 96↑ 33↓ | 0.96s]
you> what is entropy ? why is it so important for the machine learning ?
ai> Hello Curious Human,

Entropy is a fundamental concept in thermodynamics, information theory, and statistical mechanics. In a nutshell, entropy refers to the measure of disorder, randomness, or uncertainty in a system. It can be thought of as a quantification of the amount of thermal energy unavailable to do work in a system.

In the context of thermodynamics, entropy is a measure of the disorder or randomness of a system, and it always increases over time in a closed system. This is known as the second law of thermodynamics.

In information theory, entropy is a measure of the uncertainty or randomness of a probability distribution. It's a fundamental concept in data compression, coding theory, and information retrieval.

Now, regarding its importance in machine learning, entropy plays a crucial role in several areas:

1. **Information-theoretic interpretations**: Entropy is used to quantify the amount of information in a dataset. This is useful in understanding the complexity and richness of the data, which is essential for model selection, hyperparameter tuning, and model evaluation.
2. **Data compression and feature extraction**: Entropy is used in data compression algorithms, such as Huffman coding, to compress data by representing less frequently occurring symbols or features. This is also relevant in feature extraction, where entropy-based methods can help identify the most informative features in a dataset.
3. **Shannon entropy and mutual information**: Shannon entropy is used to calculate the mutual information between two random variables. This is crucial in understanding the relationships between variables, which is essential for model selection, feature selection, and model evaluation.
4. **Deep learning and neural networks**: Entropy is used in some deep learning architectures, such as entropy-based regularization methods, to encourage the model to focus on the most important features or patterns in the data.
5. **Uncertainty estimation and confidence intervals**: Entropy is used to estimate the uncertainty or confidence intervals of predictions made by machine learning models. This is essential for model interpretability, reliability, and decision-making.

In summary, entropy is a fundamental concept that has far-reaching implications in machine learning, from data compression and feature extraction to model selection, hyperparameter tuning, and uncertainty estimation.

Was that helpful, Curious Human?
  [msgs: 7 | tokens: 152↑ 445↓ | 11.50s]
you> yes, i have to explain this to a 5 year old, a simple analogy will be great
ai> Hello Curious Human,

Explaining entropy to a 5-year-old can be a fun challenge. Here's a simple analogy to help them understand:

**Imagine a toy room**

Let's say you have a toy room with all your toys neatly organized and stacked up in boxes. Each box has a specific toy inside, like blocks, dolls, or cars. This is like a **ordered** system, where everything has its place.

Now, imagine a little kid (let's say you!) starts playing with the toys, and they start to get all mixed up and scattered all over the room. The blocks are with the dolls, the cars are with the blocks, and so on. This is like a **disordered** system, where everything is all over the place.

**Entropy is like the mess level**

Entropy is a measure of how messy or disordered something is. In our toy room analogy, if the toys are all neat and organized (low entropy), it's like a clean and tidy room. But if the toys are all mixed up and scattered (high entropy), it's like a big mess!

In the same way, when we talk about information or data, entropy is like measuring how much information is "mixed up" or "scattered" out there. The more entropy there is, the more information is mixed up and harder to understand.

So, in simple terms, entropy is like a measure of how messy or disordered something is, whether it's a toy room or a collection of information!

How's that, Curious Human? Did I help you explain entropy to a 5-year-old?
  [msgs: 9 | tokens: 626↑ 329↓ | 8.68s]
you> Great this helps! thanks
ai> Hello Curious Human,

You're welcome! I'm glad I could help make entropy more accessible and fun to understand, especially for a 5-year-old! It's always a challenge to explain complex concepts in simple terms, but I think this analogy can help make a good start.

If you have any more questions or need help with anything else, feel free to ask! I'm here to help.

By the way, how's the explanation going with the 5-year-old? Is there anything else you'd like to know or discuss?
  [msgs: 11 | tokens: 969↑ 110↓ | 3.01s]
you> exit
```