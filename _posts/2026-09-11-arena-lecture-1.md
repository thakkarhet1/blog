---
layout: post
title: Arena-Lecture 1
date: '2026-09-11 17:49:19'
obsidian_sync: true
obsidian_source: AI safety + Alignment/Transformer/Arena-Lecture 1.md
---

 weights and biases API key: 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

A key idea of transformers is the [residual stream as output accumulation](https://www.lesswrong.com/posts/X26ksz4p3wSyycKNB/gears-level-mental-models-of-transformer-interpretability#Residual_Stream_as_Output_Accumulation:~:text=The%20Models-,Residual%20Stream%20as%20Output%20Accumulation,-The%20residual%20stream). As we move through the layers of the model, shifting information around(Attention) and processing it(MLP), the values in the residual stream represent the accumulation of all the inferences made by the transformer up to that point.
- Attention is an information Mover
- MLPs are information processors/knowledge storage/memory management
- Residual stream is the medium of communication for everything(attention moves information in residual stream, mlp's edit info in residual stream)

#### to look into later
---
cache

{% raw %}
```
logits, cache = reference_gpt2.run_with_cache(tokens)

for activation_name, activation in cache.items():
# Only print for first layer
	if ".0." in activation_name or "blocks" not in activation_name:
		print(f"{activation_name:30} {tuple(activation.shape)}")
```
{% endraw %}

{% raw %}
```
hook_embed (1, 35, 768) hook_pos_embed (1, 35, 768) blocks.0.hook_resid_pre (1, 35, 768) blocks.0.ln1.hook_scale (1, 35, 1) blocks.0.ln1.hook_normalized (1, 35, 768) blocks.0.attn.hook_q (1, 35, 12, 64) blocks.0.attn.hook_k (1, 35, 12, 64) blocks.0.attn.hook_v (1, 35, 12, 64) blocks.0.attn.hook_attn_scores (1, 12, 35, 35) blocks.0.attn.hook_pattern (1, 12, 35, 35) blocks.0.attn.hook_z (1, 35, 12, 64) blocks.0.hook_attn_out (1, 35, 768) blocks.0.hook_resid_mid (1, 35, 768) blocks.0.ln2.hook_scale (1, 35, 1) blocks.0.ln2.hook_normalized (1, 35, 768) blocks.0.mlp.hook_pre (1, 35, 3072) blocks.0.mlp.hook_post (1, 35, 3072) blocks.0.hook_mlp_out (1, 35, 768) blocks.0.hook_resid_post (1, 35, 768) ln_final.hook_scale (1, 35, 1) ln_final.hook_normalized (1, 35, 768) unembed.hook_in (1, 35, 768) unembed.hook_out (1, 35, 50257)
```
{% endraw %}

`run_with_cache` tells the model to cache *all* intermediate activations. 

---
`einops`

- https://github.com/arogozhnikov/einops/blob/main/docs/2-einops-for-deep-learning.ipynb
- https://rockt.ai/2018/04/30/einsum

Einops ("Einstein-inspired notation for operations") also lets you reshape, permute, and reduce tensors using readable string patterns instead of cryptic calls to `view`, `permute`, `reshape`, and `transpose`. Once you use it in transformer code, it's hard to go back.

**`rearrange`** — reshapes and permutes without changing data:

{% raw %}
```python
from einops import rearrange, reduce, repeat

x = torch.randn(2, 3, 4, 5)  # (batch, channels, height, width)
y = rearrange(x, 'b c h w -> b (h w) c')  # (2, 20, 3)
```
{% endraw %}

**`reduce`** — reshape plus reduction (mean, sum, max, min, prod):

{% raw %}
```python
y = reduce(x, 'b c h w -> b c', 'mean')  # global average pool
```
{% endraw %}

**`repeat`** — reshape plus broadcasting/tiling:

{% raw %}
```python
mask = torch.ones(10)
y = repeat(mask, 'n -> b n', b=32)  # (32, 10)
```
{% endraw %}

There's also `einops.layers.torch.Rearrange` and `Reduce` — `nn.Module` versions you can drop into `nn.Sequential`.

Traditional PyTorch code looks like:

{% raw %}
```python
# Multi-head attention split — the traditional way
B, N, D = x.shape
q = self.q_proj(x).view(B, N, self.n_heads, self.head_dim).transpose(1, 2)
# q shape: (B, n_heads, N, head_dim) — you have to trace it mentally
```
{% endraw %}

With einops:

{% raw %}
```python
q = rearrange(self.q_proj(x), 'b n (h d) -> b h n d', h=self.n_heads)
```
{% endraw %}

The `(h d)` on the input side tells the reader that the last dimension is head-count times head-dim, and the right side shows exactly how they're laid out afterward.

Here's a compact multi-head self-attention using einops:

{% raw %}
```python
import torch
import torch.nn as nn
import torch.nn.functional as F
from einops import rearrange

class MultiHeadAttention(nn.Module):
    def __init__(self, dim, n_heads):
        super().__init__()
        self.n_heads = n_heads
        self.scale = (dim // n_heads) ** -0.5
        self.qkv = nn.Linear(dim, dim * 3)
        self.proj = nn.Linear(dim, dim)

    def forward(self, x):
        # x: (batch, seq, dim)
        qkv = self.qkv(x)  # (b, n, 3*dim)
        q, k, v = rearrange(qkv, 'b n (three h d) -> three b h n d',
                            three=3, h=self.n_heads)

        attn = torch.einsum('b h i d, b h j d -> b h i j', q, k) * self.scale
        attn = attn.softmax(dim=-1)

        out = torch.einsum('b h i j, b h j d -> b h i d', attn, v)
        out = rearrange(out, 'b h n d -> b n (h d)')
        return self.proj(out)
```
{% endraw %}

Notice how `three b h n d` unpacks the fused Q/K/V projection and the head split in one line. And `einsum` (technically a separate op but philosophically related) handles the attention matmuls with the same named-axis clarity.

For Vision Transformers, patchifying an image is a one-liner:

{% raw %}
```python
# (b, c, h, w) -> (b, num_patches, patch_dim)
patches = rearrange(image, 'b c (h p1) (w p2) -> b (h w) (c p1 p2)',
                    p1=16, p2=16)
```
{% endraw %}

Compare that to the traditional approach with `unfold` and reshape chains — the einops version tells you exactly what's happening: split height into `h` groups of size `p1`, same for width, then flatten.

Practical tips

- **Use named axes literally** — `b n d` for batch/sequence/dim is the standard convention. Once you adopt it, patterns across your codebase become instantly readable.
- **Pass sizes as kwargs when they're ambiguous.** `rearrange(x, 'b (h d) -> b h d', h=8)` tells einops (and the reader) that the fused dim splits into 8 heads. Without `h=`, einops can't infer the split.
- **`einops.einsum`** exists too, wrapping `torch.einsum` with named-axis strings. Some people prefer it for consistency: `einsum(q, k, 'b h i d, b h j d -> b h i j')`.
- **The layer versions** (`Rearrange`, `Reduce`) are great inside `nn.Sequential` — e.g., patch embedding for a ViT:
    
{% raw %}
    ```python
    nn.Sequential(    Rearrange('b c (h p1) (w p2) -> b (h w) (c p1 p2)', p1=16, p2=16),    nn.Linear(3 * 16 * 16, embed_dim),)
    ```
{% endraw %}
    
- **Shape errors are readable.** If you get a dimension wrong, einops tells you which named axis mismatched, not just "expected size 768, got 512."

---
Attention:
https://raw.githubusercontent.com/chloeli-15/ARENA_img/main/img/transformer-attn-30.png
https://raw.githubusercontent.com/chloeli-15/ARENA_img/refs/heads/main/img/qkv.png

Circuitsvis:
It's useful to visualize and play around with attention patterns

wandb:
https://docs.wandb.ai/models/quickstart

transformers:
https://raw.githubusercontent.com/chloeli-15/ARENA_img/main/img/transformer-full-updated.png

Transformers circuit threads:
https://transformer-circuits.pub/2022/toy_model/index.html


