# Chapter 2 — k-Nearest Neighbors (k-NN)

🎬 **Video:** [watch / download ch2.mp4](../docs/v/ch2.mp4) · 🌐 [interactive version with the quiz](../docs/index.html#ch2)

## Simplified course

"Tell me who your neighbors are, and I'll tell you who you are." Points that are close usually have the same class.

- **Supervised**, for classification and regression.
- **Non-parametric:** no fixed model shape.
- **Instance-based:** keeps all training examples as references.
- **Lazy:** does nothing at training time; all the work happens at prediction.

### The algorithm in 5 steps

1.  Choose K.
2.  Compute the distance from the new point to every point.
3.  Keep the K closest.
4.  Count the classes among them.
5.  The majority class wins.

### Choosing K

- **Small K** (like 1): very local, sensitive to noise → overfitting.
- **Big K**: smoother, but can miss real details → underfitting.
- Changing K can change the answer (k=1 green, k=5 blue in the video).

### Distances

> **Euclidean** = straight line: √(Δx² + Δy²). A(1,1), B(5,4) → √(16+9) = **5**.  
> **Manhattan** = walk on a grid: \|Δx\| + \|Δy\| = 4 + 3 = **7**.

Others: Minkowski, Jaccard, Hamming. You can also weight neighbors: weight = 1 / distance, so closer neighbors count more.

### Scaling is a must

Age (18–70) vs income (5,000–100,000): without scaling, income dominates every distance.

- **Min-Max** → values in \[0, 1\]. Sensitive to outliers.
- **Z-score (standardization)** → mean 0, standard deviation 1. Not bounded.

### Regression, pros & cons

- Regression: **average** of the neighbors' values (180, 190, 200 → 190).
- Pros: simple, intuitive, good baseline.
- Cons: slow prediction on big data, memory-hungry, needs scaling, hurt by useless features and high dimensions.
- Speed-ups: KD-tree, Ball-tree, approximate NN. They speed up search, they don't fix bad features.


## MCQ — test yourself

_Pick your answer, then click **Show answer**._

**1. k-NN is called 'lazy' because…**

- A. It doesn't build a model during training, it just stores data
- B. It uses few features
- C. It never makes predictions
- D. It is slow to code

<details><summary>Show answer</summary>

✅ **A. It doesn't build a model during training, it just stores data** — Lazy learning: all the work happens at prediction time.

</details>

**2. What is the LAST step of k-NN classification?**

- A. Normalize the data
- B. Compute distances
- C. Assign the majority class among the K neighbors
- D. Choose K

<details><summary>Show answer</summary>

✅ **C. Assign the majority class among the K neighbors** — Choose K → distances → K closest → count → majority wins.

</details>

**3. Euclidean distance between A(1,1) and B(5,4)?**

- A. 7
- B. 5
- C. 25
- D. 3

<details><summary>Show answer</summary>

✅ **B. 5** — √(4² + 3²) = √25 = 5.

</details>

**4. Manhattan distance between A(1,1) and B(5,4)?**

- A. 12
- B. 5
- C. 1
- D. 7

<details><summary>Show answer</summary>

✅ **D. 7** — |4| + |3| = 7.

</details>

**5. A very small K (like K=1) tends to…**

- A. Be sensitive to noise and overfit
- B. Ignore all neighbors
- C. Underfit
- D. Need no distance

<details><summary>Show answer</summary>

✅ **A. Be sensitive to noise and overfit** — K=1 follows every noisy point → overfitting.

</details>

**6. Why must we scale features before k-NN?**

- A. Because k-NN needs labels
- B. To make training faster
- C. Because a big-range feature (income) would dominate the distance
- D. It is not needed

<details><summary>Show answer</summary>

✅ **C. Because a big-range feature (income) would dominate the distance** — k-NN relies on distances, so the scale of each feature matters a lot.

</details>

**7. Z-score standardization gives…**

- A. Only integers
- B. Mean 0 and standard deviation 1
- C. Mean 1 and std 0
- D. Values between 0 and 1

<details><summary>Show answer</summary>

✅ **B. Mean 0 and standard deviation 1** — Min-Max → [0,1]. Z-score → mean 0, std 1.

</details>

**8. k-NN regression: neighbors are 180, 190, 200. Prediction?**

- A. 570
- B. 180
- C. 190
- D. 200

<details><summary>Show answer</summary>

✅ **C. 190** — Regression = average of neighbors' values.

</details>

**9. Main cost problem of k-NN on a big dataset?**

- A. Prediction is slow (distances to many points)
- B. Training is very slow
- C. It needs a GPU
- D. It can't store data

<details><summary>Show answer</summary>

✅ **A. Prediction is slow (distances to many points)** — Training = just storing. Prediction = computing lots of distances.

</details>
