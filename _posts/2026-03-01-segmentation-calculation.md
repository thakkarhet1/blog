---
layout: post
title: Segmentation Calculation
date: '2026-03-01 19:27:25'
obsidian_sync: true
obsidian_source: Source Localization/Pre-req/Segmentation calculation.md
tags:
- eeg
- signal-processing
- bci
---

### How long is one frame?

EEGMMIDB samples at **160 Hz** — meaning 160 frames per second, so:

{% raw %}
```
1 frame = 1/160 seconds = 6.25ms
```
{% endraw %}

---

### Window = 10

{% raw %}
```
10 frames × 6.25ms = 62.5ms
```
{% endraw %}

---

### Window = 160

{% raw %}
```
160 frames × 6.25ms = 1000ms = 1 second
```
{% endraw %}

---

### How many cycles fit in a window?

A cycle at frequency F takes `1/F` seconds. So cycles that fit in a window:

{% raw %}
```
cycles = window_duration × frequency
```
{% endraw %}

**For window=160 (1 second):**

| Rhythm    | Frequency | Cycles in 1s |
| --------- | --------- | ------------ |
| Mu low    | 8 Hz      | 8 cycles     |
| Mu high   | 12 Hz     | 12 cycles    |
| Beta low  | 13 Hz     | 13 cycles    |
| Beta high | 30 Hz     | 30 cycles    |

**For window=10 (62.5ms):**

|Rhythm|Frequency|Cycles in 62.5ms|
|---|---|---|
|Mu low|8 Hz|0.5 cycles|
|Mu high|12 Hz|0.75 cycles|
|Beta low|13 Hz|0.81 cycles|
|Beta high|30 Hz|1.875 cycles|

## Related
Mu Rhythm  [Beta Waves]({% post_url 2026-02-12-beta-waves-13-30hz %})  [ERD-ERS]({% post_url 2026-02-13-erd-ers %})
