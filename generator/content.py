# Each chapter: list of scenes. Scene = dict(title, diagram, steps=[(bullet or None, narration)])
# Bullets build up one by one; each step gets its own narration clip.

CH = {}

CH[1] = dict(
    name="Chapter 1", title="Introduction to Machine Learning",
    subtitle="Real problem → data → learning → generalization",
    scenes=[
        dict(title="What is Machine Learning?", diagram="ml_box", steps=[
            ("A computer learns from examples", "Welcome to chapter one. So, what is machine learning? Simply put, it is a way for a computer to learn from examples, instead of us writing every rule by hand."),
            ("Then it predicts on new cases", "After learning, the computer can make predictions or decisions about new examples it has never seen before."),
        ]),
        dict(title="Inputs, model, prediction", diagram="x_model_y", steps=[
            ("X = the inputs (the data we give)", "Here are three small letters to remember. X is the input. It is the data we give to the model."),
            ("y = the real answer (ground truth)", "Y is the real answer, also called the ground truth or the target."),
            ("ŷ (y-hat) = the model's guess", "And y hat is the guess made by the model. The whole goal is simple: we want the guess, y hat, to be as close as possible to the real answer, y."),
        ]),
        dict(title="Anatomy of a dataset", diagram="dataset", steps=[
            ("Row = one instance (one example)", "Now let's look at a dataset. It is just a table. Each row is one example, called an instance. Here, each row is one patient."),
            ("Columns = features (the clues)", "The input columns are called features. They are the clues, like age, tumor size and texture."),
            ("Last column = label (the answer)", "The last column is the label. It is the answer we want to predict: benign or malignant. The model reads the features, and learns to predict the label."),
        ]),
        dict(title="Three families of learning", diagram="three_families", steps=[
            ("Supervised: we have the answers (labels)", "There are three big families of learning. In supervised learning, we have the answers. Every example comes with its label, like a teacher correcting your homework."),
            ("Unsupervised: no answers, find groups", "In unsupervised learning, there are no labels. The model must find hidden groups or patterns by itself."),
            ("Reinforcement: learn by trial + reward", "In reinforcement learning, an agent learns by trying actions. Good actions give a reward, bad actions give a penalty. Think of a robot learning to walk, or a player learning a video game."),
        ]),
        dict(title="Classification vs Regression", diagram="class_vs_reg", steps=[
            ("Classification → a category (spam / not spam)", "Supervised learning has two main tasks. Classification predicts a category. For example: is this email spam or not spam? Is the tumor benign or malignant?"),
            ("Binary = 2 classes, multi-class = more", "If there are only two classes, it is binary classification. If there are more, like the digits zero to nine, it is multi-class classification."),
            ("Regression → a number (a house price)", "Regression predicts a number instead. For example, the price of a house, or tomorrow's temperature."),
        ]),
        dict(title="Binary classification: the threshold", diagram="threshold", steps=[
            ("Model gives a score between 0 and 1", "In binary classification, the model usually gives a score, like a probability between zero and one."),
            ("score ≥ 0.5 → positive class (1)", "Then we use a threshold, often zero point five. If the score is above or equal to the threshold, we say: positive class. For example, a score of zero point seven eight means spam."),
            ("score < 0.5 → negative class (0)", "If the score is below the threshold, we say: negative class. A score of zero point two three means not spam."),
        ]),
        dict(title="Multi-class with binary models", diagram="ova_ovo", steps=[
            ("One-vs-All: N models, pick the highest score", "What if we have many classes, but our algorithm only knows how to handle two? Option one: one versus all. We train one model per class, like class A versus everything else. Then we pick the class with the highest score. With N classes, we need N models."),
            ("One-vs-One: one model per pair, then vote", "Option two: one versus one. We train one model for every pair of classes, and each model votes. The class with the most votes wins."),
            ("Number of models = N(N−1)/2", "The number of models is N times N minus one, divided by two. So with four classes, we need six models."),
        ]),
        dict(title="Unsupervised learning: clustering", diagram="clusters", steps=[
            ("No labels: the model finds groups alone", "Back to unsupervised learning. Imagine ten thousand customers, with no categories at all. A clustering algorithm groups customers that look similar."),
            ("Clustering finds groups / classification uses known classes", "Remember the difference: clustering discovers new groups. Classification uses classes that we already know."),
        ]),
        dict(title="The full ML process", diagram="pipeline", steps=[
            ("Problem → data → prepare → split → train → validate → test → use", "Here is the full machine learning process. We start with a real problem, collect data, clean and prepare it, split it, train the model, validate it, test it one final time, and then use it on new data."),
            ("Never judge a model only on its training data", "One golden rule: never judge a model only on the data it learned from."),
        ]),
        dict(title="Train / Validation / Test", diagram="split", steps=[
            ("Train (≈70%) = studying", "So we split our data in three parts. The training set, often about seventy percent, is where the model studies and learns."),
            ("Validation (≈15%) = mock exams", "The validation set, about fifteen percent, is like mock exams. We use it to compare settings and choose the best version of the model."),
            ("Test (≈15%) = the final exam", "The test set is the final exam. We use it only at the very end, to estimate how well the model will really do. These percentages are only an example, not a strict rule."),
        ]),
        dict(title="Generalization", diagram="fitting", steps=[
            ("Goal: work well on NEW, unseen data", "The real goal of machine learning is generalization. It means the model works well on new data it has never seen."),
            ("Underfitting: too simple, bad everywhere", "If the model is too simple, it underfits. It makes big errors on the training data, and on the test data too. It did not learn enough."),
            ("Overfitting: memorizes, bad on new data", "If the model is too complex, it overfits. It memorizes the training data, even the noise. Training error is tiny, but test error is high. Like a student who memorized an old exam, and fails when the questions change."),
            ("Best: the balanced model in the middle", "The best model is in the middle: not too simple, not too complex. That's it for chapter one. Now try the quiz!"),
        ]),
    ])

CH[2] = dict(
    name="Chapter 2", title="k-Nearest Neighbors (k-NN)",
    subtitle="Distance → neighbors → vote → prediction",
    scenes=[
        dict(title="Tell me who your neighbors are…", diagram="knn_idea", steps=[
            ("Similar things are close to each other", "Welcome to chapter two: K nearest neighbors, or K N N. The idea is a famous saying: tell me who your neighbors are, and I will tell you who you are. Points that are close to each other usually behave the same way."),
            ("Supervised: works for classification and regression", "K N N is a supervised algorithm. It works for classification and for regression."),
        ]),
        dict(title="Key properties of k-NN", diagram=None, steps=[
            ("Non-parametric: no fixed model shape", "Three words describe K N N. First, non parametric. It does not assume any fixed shape for the model."),
            ("Instance-based: keeps all training examples", "Second, instance based. It keeps all the training examples and uses them directly as references."),
            ("Lazy learning: does no work until you ask", "Third, lazy learning. During training, it does nothing except store the data. All the work happens when you ask for a prediction."),
        ]),
        dict(title="The algorithm in 5 steps", diagram="knn_steps", steps=[
            ("1. Choose K (number of neighbors)", "The algorithm is very simple. Step one: choose K, the number of neighbors."),
            ("2. Compute distance to every point", "Step two: compute the distance between the new point and every known point."),
            ("3. Keep the K closest points", "Step three: keep the K closest points."),
            ("4. Count the classes among them", "Step four: count how many neighbors belong to each class."),
            ("5. Majority class wins", "Step five: give the new point the class that appears the most. That's it!"),
        ]),
        dict(title="The effect of K", diagram="knn_k", steps=[
            ("K = 1 → green  |  K = 3 → green  |  K = 5 → blue", "Changing K can change the answer. In this example, with K equals one, the closest neighbor is green, so we say green. With K equals three, two are green and one is blue: still green. But with K equals five, three are blue and two are green, so now the answer is blue!"),
            ("Small K: very local, sensitive to noise → overfitting", "A small K makes very local decisions. It is sensitive to noise, and it can overfit."),
            ("Large K: smoother, but may ignore details → underfitting", "A large K makes smoother decisions, but if K is too large, it ignores real local details and can underfit. A middle value is usually the best compromise."),
        ]),
        dict(title="Measuring distance", diagram="distances", steps=[
            ("Euclidean: straight line, d = √(Δx² + Δy²)", "K N N needs a way to measure distance. The most common is the Euclidean distance: the straight line between two points, like a bird flying."),
            ("Example: A(1,1), B(5,4) → √(16+9) = 5", "Example: point A is at one, one and point B is at five, four. The differences are four and three. Four squared is sixteen, three squared is nine. Sixteen plus nine is twenty five, and the square root is five."),
            ("Manhattan: walk along the grid, |Δx| + |Δy|", "The Manhattan distance walks along a grid, like a taxi in city streets. You add the absolute differences: four plus three equals seven. Other distances exist too, like Minkowski, Jaccard and Hamming."),
        ]),
        dict(title="Weighted neighbors", diagram="weights", steps=[
            ("Closer neighbor = bigger vote", "We can also give closer neighbors a bigger vote. A common choice is a weight equal to one divided by the distance."),
            ("A at distance 0.10 → weight 10", "So a neighbor at distance zero point one gets a weight of ten, while a neighbor at distance zero point eight gets only one point two five. The closest point can win the vote alone."),
        ]),
        dict(title="Why scaling matters", diagram="scaling", steps=[
            ("Age: 18–70  vs  Income: 5,000–100,000", "Very important: K N N is very sensitive to scale. Imagine two features: age, between eighteen and seventy, and income, between five thousand and one hundred thousand."),
            ("Without scaling, income crushes age", "Without scaling, a difference of six thousand in income completely crushes a difference of ten years in age. The neighbors become wrong."),
            ("Min-Max → values in [0, 1]", "The fix is scaling. Min max normalization squeezes every value between zero and one. It is sensitive to outliers."),
            ("Z-score → mean 0, standard deviation 1", "Standardization, also called Z score, makes the mean zero and the standard deviation one. Now all features can be compared fairly."),
        ]),
        dict(title="k-NN for regression", diagram="knn_reg", steps=[
            ("Classification: vote  |  Regression: average", "For regression, instead of voting, we average the values of the neighbors."),
            ("Prices 180, 190, 200 → prediction 190", "If the three nearest houses cost one hundred eighty, one hundred ninety, and two hundred thousand, the prediction is their average: one hundred ninety."),
        ]),
        dict(title="Pros and cons", diagram=None, steps=[
            ("✓ Simple, intuitive, a good baseline", "The good side: K N N is simple, intuitive, and a great first model to test."),
            ("✗ Slow predictions on big datasets, uses memory", "The bad side: training is fast, but prediction is slow, because we compute the distance to every stored example. It also uses a lot of memory."),
            ("✗ Needs scaling, hates useless features and high dimensions", "It needs scaling, it is hurt by useless features, and in very high dimensions, distance becomes less meaningful."),
            ("Speed-ups: KD-tree, Ball-tree, Approximate NN", "To go faster, we can use special structures like a K D tree, a ball tree, or approximate nearest neighbors. That's the end of chapter two. Time for the quiz!"),
        ]),
    ])

CH[3] = dict(
    name="Chapter 3", title="Support Vector Machine (SVM)",
    subtitle="Find the widest street between two classes",
    scenes=[
        dict(title="What is an SVM?", diagram=None, steps=[
            ("Supervised: classification and regression", "Welcome to chapter three: the support vector machine, or S V M. It is a supervised algorithm, used for classification and regression."),
            ("Works well with many features (high dimensions)", "It works very well when there are many features, even when there are more features than examples."),
        ]),
        dict(title="Hyperplane and margin", diagram="svm_margin", steps=[
            ("Hyperplane = the line that separates the classes", "The goal of an S V M is to find the best line that separates two classes. In more dimensions, this line is called a hyperplane."),
            ("Margin = distance to the closest points", "Many lines could separate the classes. S V M chooses the one with the biggest margin. The margin is the empty space between the line and the closest points of each class. Think of building the widest possible street between two neighborhoods."),
            ("Support vectors = those closest points", "The closest points, the ones touching the edges of the street, are called support vectors. They alone decide where the line goes. That's where the name comes from."),
        ]),
        dict(title="Hard margin vs Soft margin", diagram="svm_soft", steps=[
            ("Hard margin: zero mistakes allowed", "A hard margin S V M allows no mistakes at all. Every point must be on the correct side. But real data is rarely that clean: there is noise and overlap."),
            ("Soft margin: some points may cross the line", "So we use a soft margin. It accepts that a few points may sit inside the margin, or even on the wrong side of the line."),
        ]),
        dict(title="The C parameter", diagram="svm_c", steps=[
            ("Large C → strict, few errors, narrow margin", "The C parameter controls this trade off. A large C is strict: it punishes errors strongly, so the margin becomes narrow and the model becomes rigid."),
            ("Small C → tolerant, wide margin, smoother", "A small C is tolerant: it accepts some errors to get a wider margin and a smoother model."),
            ("Default C = 1. Noisy data → small C (0.01, 0.1)", "The default value is often one. For very noisy data, use a small C, like zero point one, to avoid overfitting. For clean, well separated data, a bigger C, like ten or one hundred, can reduce errors."),
        ]),
        dict(title="Non-linear data: the kernel trick", diagram="kernel", steps=[
            ("Sometimes no straight line can separate the data", "What if the data cannot be separated by a straight line? For example, one class forms a circle inside the other."),
            ("Kernel: project data into a higher dimension", "S V M uses a trick called a kernel. It projects the data into a higher dimension, where a flat surface can separate it. Imagine lifting the inner points up, so a flat sheet can slide between the two groups."),
        ]),
        dict(title="The common kernels", diagram=None, steps=[
            ("Linear: data already separable by a line", "Here are the common kernels. The linear kernel is for data that is already separable by a straight line."),
            ("Polynomial (degree d): curves, circles, parabolas", "The polynomial kernel, with a degree d, captures curved shapes like circles or parabolas."),
            ("RBF / Gaussian (γ): very complex shapes", "The R B F kernel, also called Gaussian, handles very complex shapes, like spirals or messy clusters. It has a parameter called gamma."),
        ]),
        dict(title="The gamma (γ) parameter", diagram="gamma", steps=[
            ("Small γ: each point influences a wide area → smooth", "Gamma controls how far the influence of one training point reaches. With a small gamma, like zero point zero one, each point influences a large area, so the boundary is smooth."),
            ("Large γ: tiny influence zone → wiggly, overfitting risk", "With a large gamma, like ten, each point only influences a tiny area. The boundary becomes very wiggly, and the model risks overfitting."),
            ("gamma='scale' → computed automatically", "The setting gamma equals scale computes a good value automatically from the data. That's chapter three. Let's do the quiz!"),
        ]),
    ])

CH[4] = dict(
    name="Chapter 4", title="Image Descriptors: HOG & LBP",
    subtitle="Turn pixels into useful features",
    scenes=[
        dict(title="Why not give raw pixels to the model?", diagram="pixels", steps=[
            ("A 100×100 image = 10,000 numbers", "Welcome to the chapter on image descriptors. An image is just a grid of pixels. A one hundred by one hundred grayscale image already has ten thousand numbers. So why not give these pixels directly to a model like S V M or K N N?"),
            ("224×224 RGB = 150,528 numbers → slow, overfits", "First problem: too many numbers. A two hundred twenty four by two hundred twenty four color image has over one hundred fifty thousand values. That is slow to compute and easy to overfit."),
            ("Light changes → all pixel values change", "Second problem: lighting. The same object under stronger light gives completely different pixel values."),
            ("Small shift → a totally different vector", "Third problem: a tiny shift of the object changes the pixel vector a lot, even though for us it is exactly the same shape. And pixels don't directly describe the structure, like the edges of the eyes or the shape of the nose."),
        ]),
        dict(title="The solution: descriptors", diagram="descriptor_chain", steps=[
            ("Image → descriptor → feature vector → classifier", "The solution is feature extraction, using a descriptor. It turns the image into a smaller, more meaningful vector of features, that we then give to the classifier."),
            ("Compact enough to learn, rich enough to separate", "A good descriptor is a deal between the image and the model: small enough to learn with little data, but rich enough to separate the classes."),
            ("Shape: HOG  ·  Texture: LBP  ·  Color, frequency, CNN…", "There are families of descriptors. For shape and edges: H O G. For texture: L B P. There are also color histograms, frequency methods, and deep learning with C N Ns. Today we focus on H O G and L B P."),
        ]),
        dict(title="HOG: Histogram of Oriented Gradients", diagram="hog_grad", steps=[
            ("Gradient = how fast brightness changes, and in which direction", "H O G stands for histogram of oriented gradients. A gradient tells us where brightness changes, and in which direction. Gradients appear on edges and contours."),
            ("Question: which edge directions dominate here?", "Instead of asking: what is the exact value of each pixel? H O G asks: in this small region, which edge directions are the strongest?"),
        ]),
        dict(title="HOG step by step", diagram="hog_cells", steps=[
            ("1. Compute the gradient of each pixel", "Step one: compute the gradient, its size and its direction, for every pixel."),
            ("2. Split the image into small cells (e.g. 8×8)", "Step two: split the image into small cells, for example eight by eight pixels."),
            ("3. Each cell: histogram of directions (votes)", "Step three: in each cell, every pixel votes for its direction, with a weight equal to its strength. This gives a histogram of directions per cell. It summarizes the local shape."),
            ("4. Normalize over blocks → robust to lighting", "Step four: group cells into blocks and normalize them. This makes the description robust to changes in light and contrast."),
            ("5. Concatenate everything → the HOG vector", "Step five: put all the histograms together. This long vector is the H O G signature of the image. Important: use the same preprocessing and settings for train, validation and test."),
        ]),
        dict(title="LBP: Local Binary Pattern", diagram="lbp", steps=[
            ("Describes texture: skin, hair, wrinkles, fabric", "Now, L B P, the local binary pattern. It describes texture: smooth skin, hair, eyebrows, wrinkles, fabric."),
            ("Compare each neighbor to the center pixel", "The question is: around a pixel, which neighbors are brighter and which are darker? Take a three by three window. The center here is fifty."),
            ("neighbor ≥ center → 1   |   neighbor < center → 0", "Each neighbor greater than or equal to the center becomes a one. Each neighbor smaller than the center becomes a zero. For example, sixty is bigger than fifty, so one. Forty is smaller, so zero."),
            ("Weights 1,2,4…128 → LBP = 1+2+32+64+128 = 227", "Then each position has a weight, a power of two: one, two, four, up to one hundred twenty eight. We add the weights where the bit is one. Here we get one plus two plus thirty two plus sixty four plus one hundred twenty eight, which equals two hundred twenty seven. This number is not a brightness. It is a code describing the local texture."),
        ]),
        dict(title="What does an LBP code mean?", diagram="lbp_patterns", steps=[
            ("11111111 → flat zone  ·  11110000 → edge", "Each code tells a tiny story. All ones means a flat, uniform zone. Half ones and half zeros means an edge."),
            ("00011100 → line  ·  10101010 → irregular texture", "A small group of ones means a line. Alternating ones and zeros means an irregular texture."),
            ("LBP(P,R): P = 8 neighbors, R = radius 1", "In the general formula, P is the number of neighbors, and R is the radius. The classic case is P equals eight, R equals one."),
        ]),
        dict(title="From LBP image to feature vector", diagram="lbp_hist", steps=[
            ("Every pixel gets an LBP code", "After computing a code for every pixel, we get an L B P image."),
            ("Split into regions, count codes → histograms", "We split it into regions and, in each region, count how many times each code appears. This is a histogram."),
            ("Join the histograms: X = [H1, H2, …, Hn]", "Finally we join all region histograms into one vector. It says which micro textures appear, and how often. Normalizing the histogram lets us compare images of different sizes. End of this chapter. Quiz time!"),
        ]),
    ])

CH[5] = dict(
    name="Chapter 5", title="Decision Trees, Ensembles & Random Forest",
    subtitle="Ask simple questions — then ask many trees",
    scenes=[
        dict(title="A tree = a chain of simple questions", diagram="tree", steps=[
            ("Root question: suspicious link? yes → spam", "Welcome to the last chapter: decision trees. A tree asks simple questions until it reaches a decision. For an email: does it contain a suspicious link? If yes, it's spam."),
            ("No → known sender? → urgent words?", "If no, we check the sender. Is it known? If yes, not spam. If not, we check for urgent words."),
            ("Each path = one IF … THEN rule", "Each path from the top to the bottom is a simple rule: if this and that, then spam. That makes trees very easy to explain."),
        ]),
        dict(title="Anatomy of a tree", diagram="tree_parts", steps=[
            ("Root = first question, all the data", "The root is the first node. It holds all the training data and the first question."),
            ("Internal node = a test  ·  Branch = an answer", "An internal node is a test, and a branch is one answer to that test, like yes or no."),
            ("Leaf = final class or value  ·  Depth = longest path", "A leaf gives the final answer: a class for classification, or a value for regression. In regression, the leaf predicts the average of its values. Depth is the length of the longest path from the root."),
        ]),
        dict(title="Purity: Gini and Entropy", diagram="purity", steps=[
            ("Pure node = only one class", "How does the tree choose its questions? It wants pure groups. A pure node contains only one class, for example eight passes and zero fails. A node with only fails is also pure!"),
            ("Gini = how mixed?  ·  Entropy = how uncertain?", "Two measures check this. Gini asks: how mixed are the classes? Entropy asks: how hard is it to guess the class? Both are zero for a pure node, and highest for a fifty fifty mix."),
            ("Information gain = how much a question reduces impurity", "Information gain measures how much a question reduces the mixing. A good question, like: does the student revise regularly, splits the group into two clean groups. A useless question, like: does the student take the bus, leaves the groups as mixed as before."),
        ]),
        dict(title="CART: how a tree is built", diagram="gain_table", steps=[
            ("Try every question, compute the gain", "The CART algorithm builds the tree from top to bottom. At each node, it tries all possible questions and computes the gain for each one."),
            ("Suspicious link: gain 0.21  ·  Unknown sender: gain 0", "In our example of ten emails, the question about the suspicious link has a gain of zero point two one. The question about the unknown sender has a gain of zero. So the tree picks the suspicious link."),
            ("Greedy: best local choice, not always best tree", "Then it repeats on each child. CART is greedy: it picks the best choice right now, which does not guarantee the best tree overall."),
        ]),
        dict(title="Hyperparameters & overfitting", diagram="depth", steps=[
            ("max_depth: max number of levels", "A tree that grows without limits memorizes noise. We control it with hyperparameters. Max depth limits the number of levels."),
            ("min_samples_split / min_samples_leaf / max_leaf_nodes", "Min samples split is the minimum number of examples needed to split a node. Min samples leaf is the minimum in each leaf. Max leaf nodes limits the number of leaves."),
            ("Depth 1 → underfit · Depth 3 → good · Depth 6 → overfit", "A depth of one is too simple and underfits. A very deep tree overfits. Stronger limits make a simpler tree, weaker limits make a more complex tree."),
        ]),
        dict(title="One tree: pros and cons", diagram=None, steps=[
            ("✓ Easy to explain, fast, no scaling needed", "A single tree is easy to explain, fast, handles non linear relations, and does not need scaling."),
            ("✗ Unstable: small data change → very different tree", "But it is unstable. A small change in the data can produce a very different tree. And a deep tree overfits. The fix? Use many trees together!"),
        ]),
        dict(title="Ensemble learning", diagram="vote", steps=[
            ("Combine many models → more robust decision", "Ensemble learning means combining many models to get a stronger decision. Like asking many friends instead of one."),
            ("Classification: vote (2 spam vs 1 → SPAM)", "For classification, the models vote. If two trees say spam and one says not spam, the answer is spam."),
            ("Regression: average (120,135,150 → 135)", "For regression, we take the average. One hundred twenty, one hundred thirty five and one hundred fifty give one hundred thirty five."),
        ]),
        dict(title="Bagging, Boosting, Stacking", diagram=None, steps=[
            ("Bagging: parallel models on random samples (Random Forest)", "There are three strategies. Bagging trains many models in parallel, each on a random sample of the data, then combines them. This reduces variance. Random forest is an example."),
            ("Boosting: models in sequence, each fixes the last one's errors", "Boosting trains models one after another. Each new model tries to fix the mistakes of the previous ones. Examples: AdaBoost and XGBoost."),
            ("Stacking: a meta-model learns to combine different models", "Stacking combines different types of models, like S V M, random forest and K N N, and trains a final meta model to combine their answers."),
        ]),
        dict(title="Bootstrap & Out-of-Bag", diagram="bootstrap", steps=[
            ("Bootstrap = draw N times WITH replacement", "Bagging uses the bootstrap. From a dataset of N examples, we draw N examples with replacement. So some examples appear twice, and others not at all. For example, A, B, C, D, E can become A, B, B, D, E."),
            ("≈63.2% picked at least once, ≈36.8% never picked", "On average, about sixty three percent of the examples are picked at least once, and about thirty seven percent are never picked."),
            ("Out-of-Bag (OOB) = the unpicked ones → free test set", "Those unpicked examples are called out of bag. They act as a free test set for that tree, so we can evaluate the model without a separate validation set."),
        ]),
        dict(title="Random Forest", diagram="forest", steps=[
            ("Many trees, each on a bootstrap sample", "A random forest builds many decision trees, each trained on its own bootstrap sample."),
            ("At each split: try only a random subset of features", "And at each split, each tree only looks at a random subset of the features. This is controlled by max features. It makes the trees different from each other."),
            ("Combine: vote / average of probabilities", "Then the forest combines them. Scikit learn averages the probabilities of all trees, which can sometimes differ from a simple vote. For regression, it averages the values."),
        ]),
        dict(title="Random Forest hyperparameters", diagram=None, steps=[
            ("n_estimators ↑ → more stable, but slower", "Key settings: more trees, called n estimators, gives more stable predictions, but costs time and memory."),
            ("max_depth ↑ → complex trees, overfit risk", "A larger max depth makes complex trees, with a risk of overfitting."),
            ("max_features ↓ → trees less correlated", "Fewer max features makes the trees less similar to each other. And class weight helps when the classes are unbalanced. Always check the effects on the validation set. That's the end of the course. Good luck with the quiz!"),
        ]),
    ])
