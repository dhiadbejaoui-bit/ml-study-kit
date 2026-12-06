# Chapter 3 — Support Vector Machine (SVM)

🎬 **Video:** [watch / download ch3.mp4](../docs/v/ch3.mp4) · 🌐 [interactive version with the quiz](../docs/index.html#ch3)

## Simplified course

A supervised algorithm (classification + regression), strong when there are many features, even more features than examples.

### The big idea: the widest street

- **Hyperplane** = the line (or flat surface) that separates the classes.
- **Margin** = distance between the line and the closest points. SVM picks the line with the **biggest margin**.
- **Support vectors** = those closest points. They alone decide where the line goes.

### Hard vs soft margin

- **Hard margin** — Zero mistakes allowed. Only works if data is perfectly separable (rare).
- **Soft margin** — Some points may be inside the margin or even on the wrong side.

### The C parameter

> **Large C** → strict, few errors allowed, narrow margin, rigid model.  
> **Small C** → tolerant, wide margin, smoother model.  
> Default C = 1. Noisy data → small C (0.01, 0.1). Clean data → bigger C (10, 100).

### Non-linear data: kernels

If no straight line works (a circle inside another), a **kernel** projects the data into a higher dimension where a flat surface can separate it.

- **Linear:** data already separable by a line.
- **Polynomial (degree d):** curves, circles, parabolas.
- **RBF / Gaussian (γ):** very complex shapes (spirals, clusters).

### Gamma (γ)

- **Small γ** (0.01): each point influences a large area → smooth boundary.
- **Large γ** (10): tiny influence zone → wiggly boundary, overfitting risk.
- `gamma='scale'` computes a good value automatically from the data.


## MCQ — test yourself

_Pick your answer, then click **Show answer**._

**1. What does SVM try to maximize?**

- A. The number of support vectors
- B. The number of features
- C. The margin between the classes
- D. The training error

<details><summary>Show answer</summary>

✅ **C. The margin between the classes** — SVM picks the separating line with the widest margin.

</details>

**2. What are support vectors?**

- A. All training points
- B. The points farthest from the line
- C. The points closest to the line that define it
- D. The wrong predictions

<details><summary>Show answer</summary>

✅ **C. The points closest to the line that define it** — The closest points touch the margin and fix the line's position.

</details>

**3. A hard margin SVM…**

- A. Only works with images
- B. Allows some errors
- C. Allows no errors at all
- D. Uses gamma

<details><summary>Show answer</summary>

✅ **C. Allows no errors at all** — Hard margin = zero mistakes, works only on perfectly separable data.

</details>

**4. A LARGE C value makes the model…**

- A. Strict, with a narrow margin
- B. Ignore all points
- C. Use a polynomial kernel
- D. More tolerant with a wide margin

<details><summary>Show answer</summary>

✅ **A. Strict, with a narrow margin** — Large C punishes errors strongly → narrow margin, rigid model.

</details>

**5. Your data is very noisy. Which C is a better start?**

- A. C = 10
- B. C = 1000
- C. C = 100
- D. C = 0.1

<details><summary>Show answer</summary>

✅ **D. C = 0.1** — Noisy data → small C to avoid overfitting.

</details>

**6. What does a kernel do?**

- A. Deletes outliers
- B. Splits train and test
- C. Normalizes features
- D. Projects data into a higher dimension where it becomes separable

<details><summary>Show answer</summary>

✅ **D. Projects data into a higher dimension where it becomes separable** — The kernel trick lifts the data so a flat surface can separate it.

</details>

**7. Which kernel for very complex shapes like spirals?**

- A. RBF (Gaussian)
- B. Linear
- C. None
- D. Manhattan

<details><summary>Show answer</summary>

✅ **A. RBF (Gaussian)** — RBF handles complex non-linear shapes.

</details>

**8. A LARGE gamma (γ = 10) gives…**

- A. A smooth boundary
- B. A wiggly boundary with overfitting risk
- C. A linear kernel
- D. No boundary

<details><summary>Show answer</summary>

✅ **B. A wiggly boundary with overfitting risk** — Large γ = tiny influence per point → very flexible → overfitting risk.

</details>
