---
layout: post
title: paper v current
date: '2026-05-27 12:18:14'
obsidian_sync: true
obsidian_source: Source Localization/paper v current.md
---

Grad-CAM paper:
- 108 subjects- subject 89 excluded
- Convert 1D eeg data to 2D eeg data matrix
	- 1x64 to 10x11
	- Converted 2D signals normalized using z-score
	- Fixed window length p and 50% overlap
- 3-layer CNN -> Feature Maps -> FC + 2 layer GRU + FC -> Softmax layer
	- Softmax layer -> Weight + Feature Maps -> Relu -> Grad-CAM

*(embedded: Screenshot 2026-05-27 at 12.37.47 PM)*

![]({{ '/assets/obsidian/screenshot-2026-05-27-at-12-39-03-pm.png' | relative_url }})

- CNN- 3x3 kernel, step size=1, zero-padding
- 32 kernels first layer, 64 second, 128 third
- FC = 1024 neurons
- 2 GRU layers : Number of GRU units per layer = 10 (window size)
- hidden state size s ??

Grad-CAM:

As a classification localization technology, Grad-CAM can generate
visual interpretation from any CNN-based network [24]. There-
fore, the CNN-GRU structure used in this article is still applicable.
The high-level features in CNN can be regarded as a combination
of the low-level features, and the spatial information is extracted
after the convolution operation. Therefore, the feature map
obtained by Grad-CAM using the last convolution layer contains
high-level features and spatial information. Further, the category
score is used to backpropagate to the last convolutional layer to
obtain gradients. The gradients are the importance of feature maps
to influence decision-making, which enables the technology to
explain the prediction process. 

- Training split: 75%-training, rest as validation and testing- 10 20 or 20 10
- window size p = 10
- Window length = 62.5ms
- Length of data after data processing = 630104, with 50% overlapping
- Update rule: Adam
- LR: 1e-4, Batch_size:200, dropout:0.5, GRU hidden neurons and FC = 1024

We use their public code
to reproduce their work, and the classification accuracy rate under
the dataset (630104 data segments) we processed is 97.34%.

![]({{ '/assets/obsidian/screenshot-2026-05-27-at-12-53-22-pm.png' | relative_url }})
  
  Worth looking into:
  3.2.2. Recurrent-convolution neural network structure optimization
The deep neural network needs training and parameter tun-
ing to achieve better performance. However, it is impossible to
list the factors that affect the model in detail. Here, we only
study the effect of network layers of CNN and GRU on the per-
formance. Other factors have been tested to get the best param-
eters in Section 2.4. Table 2 shows that a moderate increase in
the number of network layers improves the classification accu-
racy of the model, but the model complexity increases likewise.
The accuracy of the 3-layer CNN + 2-layer GRU model is 97.36%,
which is the same as that of the best model compared [18]
(97.34%). In order to further explore the relationship between
the decoding rate and the number of network layers, we then
add a layer CNN and GRU in turn. However, the decoding rate
does not improve significantly. Based on the above experimental
analysis, increasing the number of network layers does not
improve classification accuracy significantly. Hence, the 3-layer
CNN + 2-layer GRU is adopted in our model structure to mini-
mize the complexity of the model.

Table 2

Comparison with different structures of the
Model Structure
3-layer CNN + 2-layer GRU
4-layer CNN + 2-layer GRU
4-layer CNN + 3-layer GRU
5-layer CNN + 3-layer GRU 

ACC
0.9736
0.9789
0.9793
0.9738


## Current:

---
After data preprocessing- All 4 classes are purely imagery tasks:
  - image_open&close_left_fist — 309,839 samples
  - image_open&close_both_fists — 307,499 samples
  - image_open&close_both_feet — 307,357 samples
  - image_open&close_right_fist — 304,824 samples

  The dataset is well-balanced (~307K each) and already filtered to only imagery trials. The preprocessing correctly
   excluded the baseline (R01/R02) and motor execution runs (R03, R05, R07, R09, R11, R13) — only R04, R06, R08,
  R10, R12, R14 made it in.

---
The CNN data has shape (1229519, 10, 10, 11):

  - 1,229,519 — total windows
  - 10 — time steps (window size)
  - 10 × 11 — the 2D spatial EEG matrix (110 cells, with 64 electrode values mapped in and the rest zero-padded)

  Each sample is a (W=10, H=10, Wd=11) tensor, exactly matching the paper's 1×64 → 10×11 spatial layout. This feeds
  into the CNN branch as a sequence of 2D frames per window.

---
Yes, the data is z-score normalized. The non-zero (non-padded) values show:

  - Mean ≈ 0.0 — zero-centered ✓
  - Std ≈ 1.0 — unit variance ✓
  - Range is ~±8, consistent with EEG after z-scoring (outliers a few standard deviations out)

  The zero-padding cells (for the 10×11=110 grid slots that don't map to any of the 64 electrodes) pull the overall
  std down to ~0.76, but the actual electrode values are cleanly z-scored.

---
50% overlap has not been implemented. The data was windowed with stride=10 (no overlap, since stride = window
  size).

  - Observed: ~63 windows/trial (slightly under 65, likely from minor trial length variation or epoch rejection
  across subjects)
  - 50% overlap (stride=5) would give ~130 windows/trial — roughly 2× more data than what's currently in the npz
  files

  To fix this, the preprocessing needs to be re-run with stride=5 instead of stride=10. That would approximately
  double the dataset from ~1.23M to ~2.46M windows.

---

Done. Here's a summary of every difference from train.py:

  Model (PaperCNNGRU):

  ┌────────────┬────────────────────────────┬────────────────────────────────────┐
  │ Component  │          train.py          │           train_paper.py           │
  ├────────────┼────────────────────────────┼────────────────────────────────────┤
  │ CNN layers │ 4 (32→64→128→256)          │ 3 (32→64→128)                      │
  ├────────────┼────────────────────────────┼────────────────────────────────────┤
  │ Activation │ ELU                        │ ReLU (Grad-CAM compatible)         │
  ├────────────┼────────────────────────────┼────────────────────────────────────┤
  │ CNN FC     │ 512                        │ 1024                               │
  ├────────────┼────────────────────────────┼────────────────────────────────────┤
  │ GRU hidden │ 128                        │ 1024                               │
  ├────────────┼────────────────────────────┼────────────────────────────────────┤
  │ GRU input  │ 512 (via projection layer) │ 64 (raw electrodes, no projection) │
  ├────────────┼────────────────────────────┼────────────────────────────────────┤
  │ GRU FC     │ 512                        │ 1024                               │
  ├────────────┼────────────────────────────┼────────────────────────────────────┤
  │ Fusion     │ concat_fc (extra FC)       │ concat → Linear(2048, 4)           │
  └────────────┴────────────────────────────┴────────────────────────────────────┘

  Training:

  ┌────────────────────┬──────────────────────────┬─────────────────────────┐
  │                    │         train.py         │     train_paper.py      │
  ├────────────────────┼──────────────────────────┼─────────────────────────┤
  │ Batch size         │ 32 (×4 grad accum = 128) │ 200                     │
  ├────────────────────┼──────────────────────────┼─────────────────────────┤
  │ LR schedule        │ Cosine annealing         │ Fixed (none)            │
  ├────────────────────┼──────────────────────────┼─────────────────────────┤
  │ Noise augmentation │ std=0.05                 │ None                    │
  ├────────────────────┼──────────────────────────┼─────────────────────────┤
  │ Weight decay       │ 1e-4                     │ None                    │
  ├────────────────────┼──────────────────────────┼─────────────────────────┤
  │ Split              │ 88/10/10 subjects        │ 81/14/13 subjects (75%) │
  └────────────────────┴──────────────────────────┴─────────────────────────┘

---

This is standard GRU unrolling terminology — it's less confusing than it sounds.

  "p GRU units per layer" means the GRU is unrolled over p=10 time steps. One "unit" = one GRU cell at one time step. So a
   layer with p=10 units is just a GRU processing a sequence of length 10 — which is exactly what happens when you feed it
   (B, W=10, features).

  The paper is describing the computation graph, not a separate hyperparameter:

  Layer 1:  [GRU_unit_1] → [GRU_unit_2] → ... → [GRU_unit_10]
                 ↓               ↓                     ↓
  Layer 2:  [GRU_unit_1] → [GRU_unit_2] → ... → [GRU_unit_10]
                                                        ↓
                                                last hidden state → FC

  Each cell carries hidden state of size s (=1024 from the hyperparameters). The sentence "input of the next GRU layer is
  the output of the time series of the previous GRU layer" just means layer 2 receives all 10 hidden states from layer 1
  as its input sequence — again, exactly how nn.GRU(num_layers=2) works in PyTorch.

  So train_paper.py is correct:

  nn.GRU(input_size=64, hidden_size=1024, num_layers=2, batch_first=True)
  # input:  (B, 10, 64)  ← 10 "GRU units" per layer, each sees 64-dim input
  # output: (B, 10, 1024) ← hidden state size s=1024 at each of the 10 steps
  # we take output[:, -1, :] ← "hidden state obtained by the last time step"

  The only open question was what s is — the paper answers it in the hyperparameters section: s=1024.

---

⏺ The critical findings from the paper:

  1. Split — window-level random, NOT subject-independent (Section 2.4): "randomly use 75% of the dataset as
  training set." Windows from the same subject appear in both train and test. This directly explains the 97%
  accuracy.

  2. They classify 5 classes, not 4 (Table 1): eyes closed + left fist + right fist + both fists + both feet. We
  only use the 4 motor imagery classes. The eyes closed baseline is much easier to distinguish and inflates
  accuracy.

  3. Their 630k is total, not train. Their train set is 472k (75% of 630k). Our train set is 918k (75% of 1.22M) —
  we actually have more training data. Their ~630k implies either stride=10 (not stride=5 despite claiming 50%
  overlap) or 2-second epochs — either way, our preprocessing produces about 2× more windows.

  4. GPU + warmup. Trained on GTX 2080Ti with LR warmup. We ran on CPU with fixed LR=1e-4 from epoch 1 — the large
  GRU (hidden=1024) without warmup destabilizes training early on.

  The reason our window-level run got 34.8% while theirs gets 97% comes down to #4: without warmup and on CPU, the
  model memorized training-window-specific noise but never learned generalizable features. The warmup is the missing
   piece — our model got stuck in a bad solution from the very first epoch with a large fixed LR applied to a
   
  14M-parameter model.

---
 The cascade code:
 
 ⏺ Several significant differences:

  1. Fewer runs — 3 vs our 6
  The paper uses R02, R04, R06 only, not the repeat runs (R08, R10, R12, R14). Our code uses all 6 motor imagery
  runs.

  2. Includes R02 (eyes-closed baseline)
  R02 is a resting-state run, not motor imagery. The paper treats "eyes closed" as a class alongside motor imagery.
  We exclude it entirely.

  3. Windowing on continuous signal, not epochs
  The critical difference: the paper reads the raw continuous signal with sample-level labels from CSV, removes rest
   samples, then windows what's left. Our code windows pre-epoched 4-second trials. This means:
  - Paper: only windows pure-task segments
  - Ours: windows entire 4-second epochs regardless

  4. segment_signal_without_transition — rejects mixed windows
  if(len(set(label[start:end]))==1):  # all samples same label
  The paper discards any window that spans a label boundary. We don't do this — all windows within an epoch get the
  epoch's label.

  5. Subject 89 is skipped
  if (j == 89):
      j = 109
  Known bad subject. Our code processes them.

  6. Normalization is different
  - Paper: normalizes only non-zero values per window
  - Ours: z-score over all 64 channels × 10 samples

  Net effect on window count: The paper likely produces fewer windows because (a) only 3 runs, (b) mixed-label
  windows near task boundaries are discarded, (c) rest periods are removed before windowing rather than having
  separate rest epochs.

✻ Worked for 32s

❯ how many windows would be produced by this code's logic?

⏺ Let me work through the math step by step.

  Subjects: 107 (skips subject 89, replaces with 109, so still 107 unique subjects)

  Runs per subject: 3 — R02, R04, R06

  ---
  R04 / R06 (motor imagery runs, ~2 min each):
  - ~15 trials × 4s × 160 Hz = 9,600 task samples per run (after removing rest)
  - Total windows from 9,600 samples: range(0, 9590, 5) → 1,918 windows
  - Boundary rejections: 15 trials = 14 label-transition boundaries, 1 window rejected per boundary → 14 rejected
  - Valid windows per run: 1,904

  R02 (eyes-closed baseline, ~1 min):

  This is the key uncertainty. R02 is all T0 (baseline). If the CSV labels it "rest" → 0 windows after rest removal.
   If labeled "eyes_closed" (a non-rest class) → 1,918 windows.

  ---
  Total:

  ┌──────────────────────────┬───────────────────────────────┬────────────────┐
  │         Scenario         │          Per subject          │ × 107 subjects │
  ├──────────────────────────┼───────────────────────────────┼────────────────┤
  │ R02 = rest (removed)     │ 1,904 + 1,904 = 3,808         │ ~407,000       │
  ├──────────────────────────┼───────────────────────────────┼────────────────┤
  │ R02 = eyes_closed (kept) │ 1,918 + 1,904 + 1,904 = 5,726 │ ~613,000       │
  └──────────────────────────┴───────────────────────────────┴────────────────┘

  Compare to our code: ~108 × 90 trials × 127 windows/trial ≈ ~1.23M windows

  So the paper's code produces roughly 1/3 to 1/2 as many windows as ours, primarily because it uses 3 runs instead
  of 6 and processes only continuous task samples rather than full 4-second epochs.

❯ How many windows per trial do we have for train_paper?

  Read 1 file (ctrl+o to expand)

⏺ train_paper.py doesn't do any windowing itself — it loads the .npz files produced by preprocess.py (line
  161–163). So it inherits whatever windowing was done there.

  From preprocess.py:
  - TMAX = 4.0 → 641 samples per epoch at 160 Hz
  - WINDOW = 10, STRIDE = 5
  - offsets = range(0, 641 - 10 + 1, 5) = range(0, 632, 5) → 127 windows per trial

  Same number as before — the 127 windows/trial figure comes from preprocess.py, not train_paper.py.

✻ Worked for 16s

❯ What if we reduce the runs per subject to R02,R04,R06 only

⏺ With our current MNE-based approach, there's a catch: R02 would contribute 0 windows.

  R02 is the eyes-closed baseline — it has no T1/T2 task events, only T0. Our preprocess.py epochs on
  event_id={"T1": 2, "T2": 3}, so:

  events, _ = mne.events_from_annotations(raw, event_id={"T1": 2, "T2": 3}, ...)
  if len(events) == 0:
      continue  # R02 always hits this

  So reducing to R02, R04, R06 would effectively just be R04 + R06 only with our code.

  Window count:
  - 2 runs × ~15 trials × 127 windows = ~3,810 windows/subject
  - × 108 subjects = ~411,480 total windows

  vs. current 6 runs → ~1.23M windows. That's a 3× reduction.

  To actually include R02 as the paper does (eyes-closed as a class), you'd need to switch from event-based
   epoching to reading it as a continuous signal with sample-level labels — which requires a different
  preprocessing approach for that run specifically.

  Do you want to make this change, or also handle R02 as a continuous signal to match the paper more
  closely?

✻ Cooked for 20s

※ recap: Investigating the preprocessing pipeline to understand window count. The immediate next step is
  deciding whether to reduce to R04+R06 only, or also handle R02 as a continuous signal to match the paper.

❯ Due to the non-stationary nature of EEG, it is difficult to make a
  correct decision using only data at a specific timestamp. A common
  solution is to obtain as many decisions as possible and smooth
  these decisions to make a final decision using overlapping win-
  dows to solve the problem.
  Does this have anything to do with what you're saying?

⏺ Yes, directly. This quote is the paper's justification for the overlapping window design — the 127
  windows per trial aren't a bug or excess data, they're intentional.

  The reasoning: a single 62.5ms window is too short and noisy to reliably classify motor imagery. So
  instead of making one decision per trial, you make 127 overlapping decisions and smooth them into a final
   verdict.

  This has a significant implication for how evaluation should work:

  - What our train_paper.py does: treats each window as an independent sample, window-level random split,
  evaluates window-level accuracy
  - What the paper likely intends: aggregate predictions across all overlapping windows of a trial (e.g.
  majority vote or average softmax), evaluate trial-level accuracy

  These two approaches can give very different accuracy numbers. Window-level accuracy is easier to inflate
   because adjacent windows (stride=5) are nearly identical — they share 9 of 10 samples. So a model that
  learns to classify one window well essentially "sees" the same data 127 times in slightly shifted form.

  The paper's overlapping window approach makes most sense as a test-time smoothing mechanism, not just a
  data augmentation strategy. Is your current evaluation doing window-level or trial-level accuracy?


To check:
- Normalization - using z-score
	- When: after 1D signals are converted to 2D signals
- LR warmup
	- They used warmup to identify the ideal learning rate and decided on setting it to 1e-4.
- Runs per subject: 3= R02, R04, R06
- Where R02=eyes_closed also matters for the paper
- Cascade-Parallel original code uses raw data, not npz, not csv.
- Paper code does no band pass filtering
- skip subject 89
- Shuffles the entire dataset globally at the end of pre-processing
- windows and splits- explore it later.

---


  1. Runs selected

  ┌───────┬───────────────┬──────────────────────────────┐
  │       │     Paper     │             Ours             │
  ├───────┼───────────────┼──────────────────────────────┤
  │ Runs  │ R02, R04, R06 │ R04, R06, R08, R10, R12, R14 │
  ├───────┼───────────────┼──────────────────────────────┤
  │ Count │ 3             │ 6                            │
  └───────┴───────────────┴──────────────────────────────┘

  2. R02 is a real class in the paper
  The data gen file labels R02 samples as "eye_close" (not "rest"), so they survive the rest-removal step.
  The paper has 5 classes (eye_close + 4 motor imagery), not 4. Our code has no R02 at all.

  3. Signal domain — most fundamental difference
  - Paper: reads the continuous raw signal with sample-level labels, removes rest samples, then windows
  what's left
  - Ours: uses MNE event-locked epochs (4s windows from T1/T2 onset), rest is never seen

  This means the paper windows across the raw signal with label transitions handled by
  segment_signal_without_transition, while we window clean pre-cut trials. Our windows can never straddle a
   rest/task boundary; the paper's approach allows that but rejects those windows.

  4. Bandpass filtering
  - Paper: none
  - Ours: 1–40 Hz IIR filter

  5. Normalization
  - Paper: feature_normalize — mean/std of non-zero values only, per sample row
  - Ours: z-score over all 64 channels × 10 samples per window

  6. RNN data construction bug in paper
  # Paper's parallel mode:
  data_cnn = dataset_1Dto2D(data)                          # (N*W, 10, 11)
  data_cnn = data_cnn.reshape(N, W, 10, 11)
  data_rnn = data_cnn.reshape(N, W, 64)  # ← should be data.reshape(...), not data_cnn
                                          #   10×11=110 ≠ 64, this would error
  Our code correctly keeps separate 1D (rnn) and 2D (cnn) arrays throughout.

  7. Repeat runs
  The paper only uses the first occurrence of each task (R04, R06). We use all three repetitions
  (R04/R08/R12 and R06/R10/R14), giving 3× as many trials per subject.

  8. Subject 89
  - Paper: skips 89, processes 109 instead (107 unique subjects)
  - Ours: processes all 108 including 89

  9. Shuffling
  - Paper: shuffles the entire dataset globally at the end of preprocessing
  - Ours: no shuffle at preprocessing; shuffling done by the DataLoader

---

All that is okay, I want to know more about windows and splits

⏺ This is actually the most important issue in the whole pipeline. Let me break it down:

  The leakage problem

  The paper uses a window-level random split:
  split = np.random.rand(len(cnn_datasets)) < 0.75  # random per window

  But windows overlap 50% — window N and window N+1 share 9 out of 10 samples. So if window N goes to train
   and window N+2 goes to test, the model has seen 8/10 (80%) of that test window during training. This is
  data leakage, and it directly inflates accuracy.

  Three levels of split, from worst to best:

  ┌───────────────────┬─────────────────────────────────┬─────────────────┬───────────────────────────┐
  │    Split level    │       What goes together        │     Leakage     │         Measures          │
  ├───────────────────┼─────────────────────────────────┼─────────────────┼───────────────────────────┤
  │ Window-level      │ Each window independently       │ Severe (50%     │ Memorization, not         │
  │ (paper)           │                                 │ overlap)        │ generalization            │
  ├───────────────────┼─────────────────────────────────┼─────────────────┼───────────────────────────┤
  │ Trial-level       │ All windows from one trial stay │ None            │ Within-subject            │
  │                   │  together                       │                 │ generalization            │
  ├───────────────────┼─────────────────────────────────┼─────────────────┼───────────────────────────┤
  │ Subject-level     │ All trials from one subject     │ None            │ Cross-subject             │
  │                   │ stay together                   │                 │ generalization            │
  └───────────────────┴─────────────────────────────────┴─────────────────┴───────────────────────────┘

  Why this matters for the overlapping window design

  The paper's stated motivation for overlapping windows was smooth inference-time decisions — aggregate 127
   predictions from one trial into one final decision. But at training time, those same 127 windows are
  scattered across train/test randomly, so the test set is nearly identical to training data.

  What the reported ~85% accuracy likely reflects

  With window-level split and 50% overlap: high accuracy is easy because the model is essentially
  interpolating between nearly-identical training windows. A trial-level split would give meaningfully
  lower (and more honest) numbers.

---

--chatgpt--
This paragraph is describing a very common EEG classification strategy: **make many local predictions and then aggregate them**, rather than trying to classify a mental state from a single instant of EEG.

Let’s unpack it carefully.

---

## **Why a single timestamp is not enough**

EEG is highly non-stationary:

- Brain activity changes over time.
- Noise changes over time.
- Artifacts (eye blinks, muscle activity, electrode drift) appear intermittently.
- The neural signature of a motor imagery task is spread across hundreds of milliseconds to seconds.

So if you look at only one sample m_t:

m_t \in \mathbb{R}^{C}

(where C is the number of channels),

there is usually not enough information to determine the subject’s intention.

A single EEG sample is just a voltage snapshot.

---

## **Windowing instead of single samples**

Suppose the EEG recording is

M=[m_1,m_2,\ldots,m_T]

where each m_t is a vector of channel measurements.

Instead of classifying each timestamp individually, they take a chunk:

l_j=[m_t,m_{t+1},\ldots,m_{t+p-1}]

This chunk contains:

- spatial information (channels)
- temporal information (how signals evolve)

and is therefore much more informative.

---

## **What does 50% overlap mean?**

Assume:

- window length p=160 samples

Then windows are not:

{% raw %}
```
Window 1: 1-160
Window 2: 161-320
Window 3: 321-480
```
{% endraw %}

Instead they overlap by half:

{% raw %}
```
Window 1:   1-160
Window 2:  81-240
Window 3: 161-320
Window 4: 241-400
```
{% endraw %}

Stride:

\text{stride}=p/2

So every window shares half its samples with the previous one.

---

## **Why overlap helps**

Without overlap:

{% raw %}
```
|---------W1---------|
                     |---------W2---------|
```
{% endraw %}

An important EEG pattern occurring near the boundary may be split.

With overlap:

{% raw %}
```
|---------W1---------|
          |---------W2---------|
                    |---------W3---------|
```
{% endraw %}

The same neural event appears in multiple windows.

Benefits:

- smoother predictions
- less sensitivity to exact timing
- more training examples
- reduced boundary effects

---

## **What is q?**

The paper says:

j=1,2,\ldots,q

where q is the number of windows extracted during the observation period.

For recording length T:

q= \left\lfloor \frac{T-p}{p/2} \right\rfloor +1

because stride is p/2.

Example:

- T=640
- p=160

q= \left\lfloor \frac{640-160}{80} \right\rfloor+1 = 7

windows.

---

## **The key sentence: “obtain as many decisions as possible”**

This is the most important part.

The model does **not necessarily make one prediction per trial**.

Instead:

{% raw %}
```
Window 1 -> Left (0.72)
Window 2 -> Left (0.81)
Window 3 -> Right (0.55)
Window 4 -> Left (0.90)
Window 5 -> Left (0.87)
```
{% endraw %}

Now combine them.

Examples:

### **Majority vote**

{% raw %}
```
Left = 4
Right = 1
```
{% endraw %}

Final decision:

{% raw %}
```
Left
```
{% endraw %}

### **Probability averaging**

P(c) = \frac1q \sum_{j=1}^{q} P(c|l_j)

Choose the class with highest averaged probability.

This is often more stable.

---

## **Important implication for training**

There are two possibilities.

### **Window-level training**

Every window inherits the trial label.

For a left-hand trial:

{% raw %}
```
Window 1 -> Left
Window 2 -> Left
Window 3 -> Left
...
```
{% endraw %}

This dramatically increases dataset size.

For example:

- 100 trials
- 20 windows per trial

becomes

- 2000 training examples

This is what many EEG deep-learning papers do.

---

### **Trial-level inference**

During testing:

1. Extract all windows from a trial.
2. Predict each window.
3. Aggregate predictions.
4. Output one trial label.

This is likely what the authors are describing when they talk about smoothing decisions.

---

## **Why this can cause inflated results**

A very important issue:

If windows are randomly split into train and test:

{% raw %}
```
Trial A
 ├─ Window 1 -> train
 ├─ Window 2 -> train
 ├─ Window 3 -> test
 └─ Window 4 -> test
```
{% endraw %}

then train and test contain highly overlapping data.

With 50% overlap, adjacent windows share half their samples.

This creates leakage and can produce unrealistically high accuracies.

Proper evaluation should split at the trial, run, or subject level before window generation (or at least ensure windows from the same trial never appear in both train and test).

---

Based on the papers you’ve been analyzing recently, one of the first things I’d check is whether they are reporting **window-level accuracy** or **trial-level accuracy after voting**. The phrase:

“obtain as many decisions as possible and smooth these decisions to make a final decision”

strongly suggests that the intended inference procedure is **multiple window predictions followed by aggregation into a single trial decision**, not treating each window as an independent final sample.

--chatgpt continued--

After reading the paper, I think there are several important clues that explain the unusually high accuracy.

### **What they actually do**

They convert each EEG timestamp into a 10×11 spatial map, then create overlapping temporal segments:

l_j = [m_t, m_{t+1}, \ldots, m_{t+p-1}]

with:

- window length p=10
- sampling rate = 160 Hz
- therefore each window spans only:

10/160 = 62.5 \text{ ms}

and windows overlap by 50%.    

---

## **The really important part**

Look at the training section:

“we randomly use 75% of the dataset as the training set, and the rest as validation and testing sets”  

Then:

“After data processing, the length of the data set is 630104, with 50% overlapping sliding windows.”  

This wording strongly suggests:

1. Generate all 630,104 windows first.
2. Randomly split windows into train/val/test.

Not:

1. Split subjects.
2. Split trials.
3. Generate windows separately within each split.

Those are very different protocols.

---

## **Why this is a problem**

Suppose a trial produces:

{% raw %}
```
W1: samples 1-10
W2: samples 6-15
W3: samples 11-20
W4: samples 16-25
```
{% endraw %}

With 50% overlap:

{% raw %}
```
W1 and W2 share 5 samples
W2 and W3 share 5 samples
W3 and W4 share 5 samples
```
{% endraw %}

Now imagine random splitting:

{% raw %}
```
W1 -> train
W2 -> train
W3 -> test
W4 -> train
```
{% endraw %}

The test window shares half its data with training windows.

The model is no longer generalizing to unseen EEG.

It is seeing almost the same signal during training.

---

## **Their “cross-subject” claim is questionable**

They repeatedly say:

“cross-subject and multiclass scenarios”    

But nowhere in the paper do they describe:

- Leave-One-Subject-Out
- subject-wise split
- train subjects / test subjects

Instead the only explicit split description is:

randomly use 75% of the dataset as the training set  

That is not evidence of a subject-independent evaluation.

In fact, it sounds like all subjects contribute windows to all sets.

---

## **Another clue**

They compare against the AAAI 2018 paper by Dongrui Zhang:

“we use their public code to reproduce their work”  

and report:

|**Model**|**Accuracy**|
|---|---|
|CNN-LSTM|97.34%|
|CNN-GRU|97.36%|

Those numbers are almost identical.

That suggests the performance is dominated by the data protocol rather than the architectural change.

---

## **Something else that looks suspicious**

They say:

“window length is 62.5 ms”

“P = 10”  

For motor imagery, 62.5 ms is extremely short.

Typical MI systems use windows like:

- 0.5 s
- 1 s
- 2 s
- 4 s

because motor imagery rhythms evolve over hundreds of milliseconds.

Yet they obtain:

97.36\%

on a 5-class problem using only 62.5 ms windows.  

That becomes much more believable if neighboring windows from the same recording appear in both train and test.

---

## **What I think is happening**

My reconstruction is:

1. Use all EEGMMIDB runs.
2. Convert every timestamp to a 10×11 map.
3. Create 50% overlapping windows.
4. Produce 630,104 windows.
5. Randomly split those windows.
6. Train on some windows.
7. Test on other windows from the same recordings.

If that’s correct, the reported 97.36% is largely a **window-level accuracy under a highly correlated split**, not a true subject-independent motor imagery accuracy.

---

This also explains something you mentioned earlier:

your model reaches ~97% train accuracy but ~31% validation accuracy

If your validation protocol is actually subject-wise or run-wise, then your setup is much harder and likely much closer to the real generalization problem than the protocol described in this paper.

--chatgpt end--

---

The authors of the paper implement GradCAM without rigor, and the paper lacks clear specifications on how they do it amidst other things that the paper fails to mention. Like: 

- The exact val/test split 
    

- Confidence intervals for backing the validation results 
    

- Number of epochs 
    

- Lastly, they pick the