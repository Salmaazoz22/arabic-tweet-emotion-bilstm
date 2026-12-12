# notebooks

Run them in this order. See the main `README.md` for setup.

| Notebook | Member | Step |
| --- | --- | --- |
| `02_data_split.ipynb` | Rawan | Dataset cleaning and the train / validation / test split |
| `03_preprocessing.ipynb` | Salma | Arabic text cleaning, stop words, tokenizer and padding |
| `04_embeddings.ipynb` | Kordy | AraVec embedding matrix |
| `05_model_training.ipynb` | Yassin | The paper's BiLSTM, 3 runs |
| `06_baseline_evaluation.ipynb` | Mahmoud | LSTM baseline and TF-IDF + logistic regression (validation) |
| `07_final_test_and_analysis.ipynb` | Mahmoud | One-time test run, results table, error analysis, and the bonus model on the test set (part D) |
| `08_bonus_fusion.ipynb` | Salma | Bonus: late fusion of the BiLSTM and the character TF-IDF model (validation) |
| `09_bonus_paper_dataset.ipynb` | Salma | Bonus: the original and the modified model on the paper's Indonesian dataset (10-fold cross-validation) |
| `10_demo.ipynb` | Malak | Demo app (Gradio), with the same preprocessing as training |
| `evaluation.py` | Mahmoud | The scoring function every model uses (accuracy, macro-F1, per-class scores, confusion matrix) |
