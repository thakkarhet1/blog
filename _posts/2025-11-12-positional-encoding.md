---
layout: post
title: Positional Encoding
date: '2025-11-12 18:29:57'
obsidian_sync: true
obsidian_source: History/00-Here/Projects/Transformers/Positional encoding.md
tags:
- deep-learning
- transformers
---

 s **Intuitive picture:**
	
Imagine you’re assigning each position a **unique “fingerprint” of waves**:
	
- Dim 0 might oscillate once every 10,000 positions
- Dim 1 might oscillate every 5,000
- Dim 2 every 2,500
- … and so on.
    
Each position therefore corresponds to a **unique combination of sine and cosine phases** across dimensions.
	
Because the sinusoids are continuous and periodic, the model can **learn relationships like “this token is 3 steps ahead”** by combining these patterns — essentially by learning **relative offsets** between positions.
	 
---
	

## Related
Attention  [BERT]({% post_url 2025-11-13-bert %})
