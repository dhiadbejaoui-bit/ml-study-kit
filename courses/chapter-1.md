# Chapter 1 — Introduction to Machine Learning

🎬 **Video:** [watch / download ch1.mp4](../docs/v/ch1.mp4) · 🌐 [interactive version with the quiz](../docs/index.html#ch1)

## Simplified course

**Machine learning** = a computer learns from examples, then makes predictions on new cases. Like you studying old exams, then passing a new one.

> **X** = inputs (the data we give) · **y** = the real answer · **ŷ** ("y-hat") = the model's guess. Goal: make ŷ close to y.

### A dataset is a table

- **Row** = one example (an *instance*), e.g. one patient.
- **Feature** = an input column, a clue (age, tumor size…).
- **Label** = the answer column we want to predict (benign / malignant).

### Three families of learning

- **Supervised** — We have the answers (labels). The model learns input → answer.
- **Unsupervised** — No answers. The model finds groups by itself (clustering).
- **Reinforcement** — An agent tries actions, gets a reward or a penalty, and learns.

### Classification vs regression

- **Classification** → predicts a category (spam / not spam). 2 classes = binary, more = multi-class.
- **Regression** → predicts a number (a house price, a temperature).
- **Threshold:** the model gives a score 0–1. Score ≥ 0.5 → positive class (1); below → negative class (0).
- **Decision boundary:** the line that splits the space into zones; the side a point falls on = its predicted class.

### Many classes with binary models

- **One-vs-All:** one model per class ("my class vs the rest"). N classes → N models. Pick the highest score.
- **One-vs-One:** one model per pair of classes, then a vote. N(N−1)/2 models. 4 classes → 6 models.

### The process & the 3 sets

Problem → collect data → prepare → split → train → validate → test → use. Never judge a model only on the data it learned from.

- **Train (~70%)** — The model studies here and learns its parameters.
- **Validation (~15%)** — Mock exams: compare settings, pick hyperparameters.
- **Test (~15%)** — The final exam, used once at the end.

### Generalization

- **Generalization** = doing well on new, never-seen data. That's the real goal.
- **Underfitting** = model too simple. High error on train AND test.
- **Overfitting** = model memorizes the train data (even noise). Tiny train error, big test error.
- Best = the balance in the middle.


## MCQ — test yourself

_Pick your answer, then click **Show answer**._

**1. What is machine learning, in simple words?**

- A. A computer that follows only hand-written rules
- B. A database that stores images
- C. A faster processor
- D. A computer that learns from examples to predict new cases

<details><summary>Show answer</summary>

✅ **D. A computer that learns from examples to predict new cases** — ML = learn from examples, then predict on new data.

</details>

**2. In a dataset table, what is a 'feature'?**

- A. One row (one example)
- B. The model's error
- C. An input column, a clue like age
- D. The answer we want to predict

<details><summary>Show answer</summary>

✅ **C. An input column, a clue like age** — Features are input columns. A row is an instance, the answer column is the label.

</details>

**3. What does ŷ (y-hat) mean?**

- A. The real answer
- B. The threshold
- C. The input data
- D. The model's prediction

<details><summary>Show answer</summary>

✅ **D. The model's prediction** — y is the real answer, ŷ is the model's guess. We want ŷ close to y.

</details>

**4. You have 10,000 patients with NO labels and want to discover profiles. Which type?**

- A. Unsupervised
- B. Supervised
- C. Reinforcement
- D. Regression

<details><summary>Show answer</summary>

✅ **A. Unsupervised** — No labels + discover groups = unsupervised (clustering).

</details>

**5. Predicting the exact price of a house is…**

- A. Multi-class classification
- B. Regression
- C. Clustering
- D. Binary classification

<details><summary>Show answer</summary>

✅ **B. Regression** — A number as output = regression.

</details>

**6. With a threshold of 0.5, a score of 0.78 gives…**

- A. Positive class (1)
- B. Negative class (0)
- C. Both classes
- D. No decision

<details><summary>Show answer</summary>

✅ **A. Positive class (1)** — 0.78 ≥ 0.5 → positive class.

</details>

**7. One-vs-One with 4 classes needs how many models?**

- A. 6
- B. 8
- C. 4
- D. 12

<details><summary>Show answer</summary>

✅ **A. 6** — N(N−1)/2 = 4×3/2 = 6.

</details>

**8. Train score 99.8%, test score 71%. This is…**

- A. Underfitting
- B. Clustering
- C. A perfect model
- D. Overfitting

<details><summary>Show answer</summary>

✅ **D. Overfitting** — Great on seen data, bad on new data = memorizing = overfitting.

</details>

**9. Which set is used ONLY at the very end, like a final exam?**

- A. All of them
- B. Training set
- C. Test set
- D. Validation set

<details><summary>Show answer</summary>

✅ **C. Test set** — Test = final exam. Validation = mock exams for choosing settings.

</details>
