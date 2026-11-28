| Model                               | Evaluated on                    |   Runs | Accuracy (%)   | Macro-F1 (%)   | Weighted-F1 (%)   |
|:------------------------------------|:--------------------------------|-------:|:---------------|:---------------|:------------------|
| Paper: BiLSTM (Indonesian tweets)   | 10-fold CV, validation accuracy |     10 | 70.83          | —              | —                 |
| Paper: logistic regression          | 10-fold CV                      |     10 | 62.49          | —              | —                 |
| Ours: BiLSTM (paper's model)        | our test set (950 tweets)       |      3 | 73.86 ± 1.23   | 74.39 ± 1.09   | 74.17 ± 1.10      |
| Ours: LSTM baseline (course)        | our test set (950 tweets)       |      3 | 71.54 ± 0.24   | 71.74 ± 0.41   | 71.54 ± 0.37      |
| Ours: TF-IDF words + LR             | our test set (950 tweets)       |      1 | 69.79          | 70.24          | 69.94             |
| Ours: TF-IDF character n-grams + LR | our test set (950 tweets)       |      1 | 73.16          | 73.42          | 73.17             |