---
layout: post
title: Tokenizer
date: '2025-10-17 19:21:52'
obsidian_sync: true
obsidian_source: History/00-Here/Projects/Transformers/Tokenizer.md
tags:
- deep-learning
- transformers
- nlp
---

Let's Build the Tokenizer:

##### Previous video dealt with character level encoding.

- Tokens(encodings) are used as lookup table values to find the row relevant to the word/character. That row consists of the parameters associated with the word- which are then trained.
- Encodings lookup -> embeddings

--- 
##### [GPT-2 Paper](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) [Llama-2 Paper](https://arxiv.org/abs/2307.09288) - Byte pair encoding
This video deals with chunk level encodings. 

Tokenization is important. Issues without tokenization:

- LLM can't spell words, no simple string processing, bad simple arithmetic, bad other languages including coding.
- Why is LLM not actually end-to-end modelling?
- https://tiktokenizer.vercel.app/
- Bad tokenizer:

*(embedded: Screenshot 2025-11-07 at 9.15.23 PM)* 

- More training data for english -> Bigger tokenized chunks -> less sequence length -> less computationally expensive
- Less data for Gujarati -> Smaller tokenized chunks -> more sequence length -> more computationally expensive

- Good Tokenizer:
- Number of tokens increase with gpt-4 tokenizer, and hence the token count decreased. But larger embedding table- and larger softmax.

![]({{ '/assets/obsidian/screenshot-2025-11-07-at-9-19-37-pm.png' | relative_url }})

- **Find Sweet spot for tokenizer size.**

---
##### Unicode:

- Universal code standard for text encoding.
{% raw %}
```
[ord(char) for char in "text"]
Output: 10922 134 4778 ...  <- unicode text
```
{% endraw %}
- Using unicode text straight-up is difficult because it has a lot of characters(150k) and it's also ever-growing.
- There are three types of encodings: UTF-8, UTF-16, UTF-32
- UTF-8 takes unicode point, converts it to byte strings(1-4 bytes)

- [Guide to utf8: Must read](https://www.reedbeta.com/blog/programmers-intro-to-unicode/)

- If we treat each character as a byte(0-255: which'd include the utf-8 encoding for all the english characters say), and each byte as a token, then the embedding table would be *vocab_size x embed_dim* (256 x embed_dim).
- Each char as a byte and then each byte as a token is computationally super expensive as transformers also have a limited context length(so less context goes in- also bad).
- Which is why we use compression techniques like byte-pair encoding, which'd support a larger vocabulary size (like 0-30k).

- Feeding raw byte-sequences into language models: [Paper](https://arxiv.org/abs/2305.07185)

- [Byte-pair encoding example](https://en.wikipedia.org/wiki/Byte-pair_encoding#Example_2)
- 

## Related
[BERT]({% post_url 2025-11-13-bert %})  BERT Tokenizer
