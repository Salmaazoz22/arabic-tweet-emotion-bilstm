| Model                                         | Evaluated on              | Runs   | Accuracy (%)   | Macro-F1 (%)   | Weighted-F1 (%)   |
|:----------------------------------------------|:--------------------------|:-------|:---------------|:---------------|:------------------|
| Original: BiLSTM (paper's model)              | our test set (950 tweets) | 3      | 73.86 ± 1.23   | 74.39 ± 1.09   | 74.17 ± 1.10      |
| Modified: BiLSTM + TF-IDF chars (late fusion) | our test set (950 tweets) | 3      | 75.79 ± 0.96   | 76.15 ± 0.80   | 76.01 ± 0.83      |
| Change (modified − original)                  | our test set (950 tweets) |        | +1.93          | +1.76          | +1.83             |