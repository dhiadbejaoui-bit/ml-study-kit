# Chapter 5 — Decision Trees, Ensembles & Random Forest

🎬 **Video:** [watch / download ch5.mp4](../docs/v/ch5.mp4) · 🌐 [interactive version with the quiz](../docs/index.html#ch5)

## Simplified course

### Decision tree

A chain of simple questions. Each path root → leaf = one IF … THEN rule, easy to explain.

- **Root** = first question, holds all the data. **Internal node** = a test. **Branch** = an answer. **Leaf** = final class or value. **Depth** = longest path.
- Regression leaf = the average of its values.

### Purity, Gini, entropy, gain

> **Pure node** = one class only (8/0 or 0/8). **Gini** = "how mixed?" **Entropy** = "how hard to guess?" Both are 0 when pure, max at 50/50.  
> **Information gain** = how much a question reduces the mixing. Bigger = better question.

**CART** tries every question, keeps the one with the best gain, repeats on each child. It's **greedy**: best choice now ≠ best tree overall. Example: "suspicious link?" gain 0.213 beats "unknown sender?" gain 0.

### Hyperparameters (stop overfitting)

- `max_depth` max levels · `min_samples_split` min examples to split · `min_samples_leaf` min per leaf · `max_leaf_nodes` max leaves · `criterion` gini/entropy.
- Stronger limits → simpler tree (underfit risk). Weaker → complex tree (overfit risk).
- Single tree: easy, fast, no scaling needed — but **unstable** (small data change → very different tree).

### Ensemble learning

- **Bagging** — Models in parallel on random samples, then vote/average. Reduces variance. e.g. Random Forest.
- **Boosting** — Models in sequence, each fixes the last one's errors. e.g. AdaBoost, XGBoost.
- **Stacking** — A meta-model learns how to combine different models (SVM, RF, k-NN).

<!-- -->

- Classification → vote (2 spam vs 1 → spam). Regression → average (120,135,150 → 135).
- **Bootstrap** = draw N times **with replacement**: \[A,B,C,D,E\] → \[A,B,B,D,E\].
- ≈63.2% of examples get picked, ≈36.8% never → those are **Out-of-Bag (OOB)**, a free test set.

### Random Forest

- Many trees, each on its own bootstrap sample.
- At **each split**, only a random subset of features is tried (`max_features`) → trees less similar.
- scikit-learn averages the trees' probabilities (can differ from a simple vote). Regression: average of values.
- `n_estimators`↑ more stable but slower · `max_depth`↑ overfit risk · `max_features`↓ less correlated trees · `class_weight` for unbalanced classes.


## MCQ — test yourself

_Pick your answer, then click **Show answer**._

**1. In a decision tree, a leaf…**

- A. Asks a question
- B. Gives the final class or value
- C. Holds all the data
- D. Is the first node

<details><summary>Show answer</summary>

✅ **B. Gives the final class or value** — Leaves give the answer. The root holds all the data and the first question.

</details>

**2. A node with 0 successes and 8 failures is…**

- A. Very mixed
- B. Pure
- C. Impossible
- D. Half pure

<details><summary>Show answer</summary>

✅ **B. Pure** — Pure = only one class, whichever it is.

</details>

**3. Gini is highest when the node is…**

- A. A leaf
- B. A 50/50 mix
- C. Pure
- D. Empty

<details><summary>Show answer</summary>

✅ **B. A 50/50 mix** — Max mixing (50/50) = max Gini.

</details>

**4. Why is CART called 'greedy'?**

- A. It never stops
- B. It uses many trees
- C. It uses lots of memory
- D. It picks the best split now, without checking the whole tree

<details><summary>Show answer</summary>

✅ **D. It picks the best split now, without checking the whole tree** — Best local choice ≠ guaranteed best tree overall.

</details>

**5. A very deep tree (max_depth = 6+) risks…**

- A. Underfitting
- B. Overfitting
- C. Being too simple
- D. Needing scaling

<details><summary>Show answer</summary>

✅ **B. Overfitting** — Deep tree memorizes details and noise → overfitting.

</details>

**6. Boosting means…**

- A. Models in parallel on random samples
- B. A meta-model on top of others
- C. One single tree
- D. Models in sequence, each fixing previous errors

<details><summary>Show answer</summary>

✅ **D. Models in sequence, each fixing previous errors** — Bagging = parallel, Boosting = sequential, Stacking = meta-model.

</details>

**7. Bootstrap sampling is drawing…**

- A. Without replacement
- B. Only the test set
- C. With replacement
- D. Only features

<details><summary>Show answer</summary>

✅ **C. With replacement** — With replacement → some examples repeat, some are missing.

</details>

**8. About what % of examples are Out-of-Bag for one tree?**

- A. 36.8%
- B. 63.2%
- C. 50%
- D. 0%

<details><summary>Show answer</summary>

✅ **A. 36.8%** — ≈63.2% picked, ≈36.8% never picked = OOB.

</details>

**9. In a Random Forest, the random feature subset is drawn…**

- A. At each split (node)
- B. Once for the whole forest
- C. Once per tree
- D. Never

<details><summary>Show answer</summary>

✅ **A. At each split (node)** — max_features: a new random subset at every split.

</details>

**10. 3 trees predict 210k, 225k, 215k. Random Forest regression gives…**

- A. 210k
- B. ≈216.7k
- C. 225k
- D. 650k

<details><summary>Show answer</summary>

✅ **B. ≈216.7k** — Average: (210+225+215)/3 ≈ 216.7k.

</details>
