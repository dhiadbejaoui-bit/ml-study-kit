# Chapter 4 — Image Descriptors: HOG & LBP

🎬 **Video:** [watch / download ch4.mp4](../docs/v/ch4.mp4) · 🌐 [interactive version with the quiz](../docs/index.html#ch4)

## Simplified course

### Why not raw pixels?

- Too many numbers: 100×100 = 10,000; 224×224×3 = 150,528 → slow, overfits.
- Lighting changes every pixel value even if the object is the same.
- A tiny shift gives a totally different vector.
- Pixels don't describe structure (edges of eyes, shape of nose).

> **Descriptor** = turns an image into a smaller, meaningful feature vector. Image → descriptor → vector → classifier. Compact enough to learn, rich enough to separate classes.

Families: shape (HOG, SIFT, ORB), texture (LBP, Gabor, Haralick), color histograms, frequency (FFT, wavelets), deep learning (CNN), and fusion (HOG + LBP + color).

### HOG — Histogram of Oriented Gradients (shape)

A **gradient** = where brightness changes, and in which direction. It lives on edges. HOG asks: "in this small zone, which edge directions dominate?"

1.  Compute the gradient (strength + direction) of each pixel.
2.  Split the image into cells (e.g. 8×8 pixels).
3.  In each cell, pixels vote for their direction → a histogram.
4.  Group cells into blocks and normalize → robust to lighting.
5.  Concatenate all histograms → the HOG vector.

Use the same preprocessing and HOG settings for train, validation and test.

### LBP — Local Binary Pattern (texture)

Compare each neighbor with the center pixel: neighbor ≥ center → **1**, smaller → **0**.

> Window 55 60 40 / 65 **50** 30 / 80 70 45 → bits 1 1 0 / 1 · 0 / 1 1 0.  
> Weights 1 2 4 / 128 · 8 / 64 32 16 → LBP = 1+2+32+64+128 = **227**.  
> 227 is not a brightness: it's a texture code.

- 11111111 = flat zone · 11110000 = edge · 00011100 = line · 10101010 = irregular texture.
- LBP(P,R): P = number of neighbors, R = radius. Classic: LBP(8,1).
- Reading order and starting point must stay fixed, or the code changes.
- Feature vector: split the LBP image into regions, count codes in each (histogram), join them: X = \[H1, H2, …, Hn\]. Normalize to compare images of different sizes.


## MCQ — test yourself

_Pick your answer, then click **Show answer**._

**1. Why not feed raw pixels directly to a classifier?**

- A. Pixels are always zero
- B. Too many values, sensitive to light and small shifts
- C. Images have no pixels
- D. Classifiers can't read numbers

<details><summary>Show answer</summary>

✅ **B. Too many values, sensitive to light and small shifts** — Raw pixels are huge, change with lighting and shifts, and don't describe structure.

</details>

**2. How many values in a 224×224 RGB image?**

- A. 150,528
- B. 10,000
- C. 50,176
- D. 224

<details><summary>Show answer</summary>

✅ **A. 150,528** — 224 × 224 × 3 = 150,528.

</details>

**3. HOG mainly describes…**

- A. Sound
- B. Shape / edge directions
- C. Color
- D. Texture codes only

<details><summary>Show answer</summary>

✅ **B. Shape / edge directions** — HOG = histogram of gradient directions → local shape.

</details>

**4. In HOG, why normalize over blocks?**

- A. To add colors
- B. To remove edges
- C. To make the image bigger
- D. To be robust to lighting and contrast changes

<details><summary>Show answer</summary>

✅ **D. To be robust to lighting and contrast changes** — Block normalization makes HOG robust to light/contrast.

</details>

**5. In LBP, a neighbor ≥ the center pixel becomes…**

- A. 255
- B. The center value
- C. 1
- D. 0

<details><summary>Show answer</summary>

✅ **C. 1** — ≥ center → 1, smaller → 0.

</details>

**6. Bits weighted with 1,2,32,64,128 give an LBP code of…**

- A. 255
- B. 227
- C. 50
- D. 127

<details><summary>Show answer</summary>

✅ **B. 227** — 1 + 2 + 32 + 64 + 128 = 227.

</details>

**7. The LBP code 11111111 means…**

- A. An edge
- B. An irregular texture
- C. A uniform / flat zone
- D. A line

<details><summary>Show answer</summary>

✅ **C. A uniform / flat zone** — All neighbors ≥ center → flat zone.

</details>

**8. In LBP(8,1), what are 8 and 1?**

- A. 8 pixels wide, 1 tall
- B. 8 bits, 1 class
- C. 8 neighbors, radius 1
- D. 8 regions, 1 histogram

<details><summary>Show answer</summary>

✅ **C. 8 neighbors, radius 1** — P = number of neighbors, R = radius.

</details>

**9. How does LBP build the final feature vector?**

- A. The single code of the center pixel
- B. Average of all pixels
- C. Histograms of codes per region, joined together
- D. Raw pixel list

<details><summary>Show answer</summary>

✅ **C. Histograms of codes per region, joined together** — Count codes per region (histogram), then concatenate: X = [H1, …, Hn].

</details>
