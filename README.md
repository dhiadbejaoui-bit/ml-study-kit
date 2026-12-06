# 🧠 ML Study Kit — Machine Learning, the easy way

Narrated video lessons, simplified courses and MCQ quizzes for 5 Machine Learning chapters.
Everything is explained in plain, beginner-friendly English.

> **Interactive site:** once GitHub Pages is on (see below), open
> `https://<your-username>.github.io/ml-study-kit/` to get the videos, notes and clickable quizzes with scores.

## 📚 Chapters

| # | Chapter | Video | Course + MCQ | Interactive |
|---|---------|-------|--------------|-------------|
| 1 | Introduction to Machine Learning | [▶ ch1.mp4](docs/v/ch1.mp4) · 5:01 | [chapter-1.md](courses/chapter-1.md) | [open](docs/index.html#ch1) |
| 2 | k-Nearest Neighbors (k-NN) | [▶ ch2.mp4](docs/v/ch2.mp4) · 4:18 | [chapter-2.md](courses/chapter-2.md) | [open](docs/index.html#ch2) |
| 3 | Support Vector Machine (SVM) | [▶ ch3.mp4](docs/v/ch3.mp4) · 3:07 | [chapter-3.md](courses/chapter-3.md) | [open](docs/index.html#ch3) |
| 4 | Image Descriptors: HOG & LBP | [▶ ch4.mp4](docs/v/ch4.mp4) · 4:28 | [chapter-4.md](courses/chapter-4.md) | [open](docs/index.html#ch4) |
| 5 | Decision Trees, Ensembles & Random Forest | [▶ ch5.mp4](docs/v/ch5.mp4) · 5:32 | [chapter-5.md](courses/chapter-5.md) | [open](docs/index.html#ch5) |

**How to study each chapter:** watch the video → read the simplified course → take the MCQ.
On GitHub, the MCQs in `courses/` use clickable **Show answer** boxes. On the website they are scored, shuffled and give instant feedback.

## 🌐 Turn on the interactive website (GitHub Pages)

1. Push this repo to GitHub.
2. Go to **Settings → Pages**.
3. Under **Build and deployment → Source**, choose **GitHub Actions**.
4. The included workflow (`.github/workflows/pages.yml`) publishes the `docs/` folder on every push to `main`.
5. Your site appears at `https://<your-username>.github.io/<repo-name>/`.

Each chapter has its own link: add `#ch1` … `#ch5` to the end of the URL.

## 📁 What's inside

```
ml-study-kit/
├── docs/                 ← the interactive website (GitHub Pages)
│   ├── index.html        ← videos + notes + quizzes, all in one page
│   └── v/ch1..ch5.mp4    ← the narrated videos (720p, English voice)
├── courses/              ← simplified courses + MCQs in Markdown
│   └── chapter-1..5.md
└── generator/            ← Python code that made the videos
```

## 🎬 Regenerate or edit the videos

The videos are built from code, so you can change the narration or the slides and rebuild.
Details are in [generator/README.md](generator/README.md).

- **Voice:** [Kokoro-82M](https://github.com/thewh1teagle/kokoro-onnx), an open-source text-to-speech model (voice `af_heart`)
- **Slides:** drawn with Pillow
- **Video:** assembled with FFmpeg

## 📝 Notes

- Source: course slides by Dr. Ing. Ones Sidhom (Machine Learning, 2026–2027). The originals are in French; this kit explains them simply in English.
- French ↔ English: *surapprentissage* = overfitting · *sous-apprentissage* = underfitting · *marge* = margin · *arbre de décision* = decision tree · *forêt aléatoire* = random forest · *noyau* = kernel.
