# Arabic Tweet Emotion Classification with BiLSTM

This project re-implements the Bidirectional LSTM (BiLSTM) emotion classifier proposed by Glenn, LaCasse & Cox (2023), originally applied to Indonesian tweets, and adapts it to Arabic. We train and evaluate the model on the "Emotional Tone" dataset of Arabic Egyptian tweets (https://github.com/amrmalkhatib/Emotional-Tone), which we refer to in this project as the Arabic Egyptian Twitter Emotion Dataset (AETD), classifying each tweet into one of five emotion classes: **anger**, **joy**, **sadness**, **love** and **fear**.

## Paper

Glenn, A., LaCasse, P. & Cox, B. (2023). Emotion classification of Indonesian Tweets using Bidirectional LSTM. *Neural Computing and Applications* 35, 9567–9578. https://doi.org/10.1007/s00521-022-08186-1

## Dataset

Original name: **Emotional Tone** – https://github.com/amrmalkhatib/Emotional-Tone

In this project we refer to it as **AETD** (Arabic Egyptian Twitter Emotion Dataset).

Citation: Al-Khatib, A. & El-Beltagy, S. R. (2018). Emotional Tone Detection in Arabic Tweets. In *CICLing 2017, Revised Selected Papers, Part II* (pp. 105–114). Springer. https://doi.org/10.1007/978-3-319-77116-8_8

After cleaning: 6,331 tweets, split 70/15/15 with stratification and seed 42 into train (4,431), validation (950) and test (950). Details in `data/README.md`.

## Team

| Member | Role |
| --- | --- |
| Saied | Paper analysis and report lead |
| Rawan | Dataset and split |
| Salma | Arabic preprocessing and tokenization; repository; bonus (late fusion, paper's dataset) |
| Kordy | Embeddings (AraVec) |
| Yassin | Model and training |
| Mahmoud | Baseline and evaluation |
| Malak | Presentation and demo app |

## Repository structure

- `data/` – the split files (train / validation / test), the cleaned text, the padded sequences, the tokenizer and the AraVec embedding matrix.
- `notebooks/` – one notebook per step, numbered in the order they run (see `notebooks/README.md`), and `evaluation.py`, the scoring function every model uses.
- `results/` – every table and figure the notebooks produce. `results/README.md` says which notebook writes each file.
- `report/` – the report sections and the block diagram.
- `requirements.txt` – the library versions we used.

The trained models (`.keras`) are not in the repository: they are too large for GitHub and are blocked by `.gitignore`. Notebook 05 trains them.

## How to run

All notebooks were run on **Google Colab**. Notebooks 05, 06 and 09 train neural networks and need a GPU (Runtime → Change runtime type → T4 GPU); the others run on a CPU.

**1. Put the repository and our trained models on Google Drive.** In a new Colab notebook, run once:

```python
from google.colab import drive
drive.mount("/content/drive")
!mkdir -p /content/drive/MyDrive/dl_project
%cd /content/drive/MyDrive/dl_project
!git clone https://github.com/Salmaazoz22/arabic-tweet-emotion-bilstm.git
# our trained models (.keras files)
!gdown --folder https://drive.google.com/drive/folders/1IG_s9IZu9yWJe71D7ev_3WtYdlNHVDGs -O /content/drive/MyDrive/dl_project/models
```

This gives the two folders the notebooks look for:
- `MyDrive/dl_project/arabic-tweet-emotion-bilstm` – the repository
- `MyDrive/dl_project/models` – our trained models: the 3 BiLSTM runs (`original_seed42/43/44.keras`) and 2 short runs from the live-change cell of notebook 05 (`live_*.keras`). They can also be downloaded by hand from https://drive.google.com/drive/folders/1IG_s9IZu9yWJe71D7ev_3WtYdlNHVDGs. The baseline models are not included: notebook 06 retrains them (about a minute per run on a T4) and saves them in the same folder.

Notebooks 06, 07, 08 and 10 check that these models give exactly our validation scores. Notebook 05 retrains the BiLSTM and by default saves the new models over ours; to keep ours, set `USE_DRIVE = False` in its first code cell, and the new models go to the Colab disk instead. GPU training is not fully deterministic, so retrained models give slightly different numbers.

**2. Open the notebooks from Drive** (`dl_project/arabic-tweet-emotion-bilstm/notebooks`) and run each one top to bottom (Runtime → Run all). Colab already has TensorFlow, Keras, NumPy, pandas, scikit-learn, NLTK and matplotlib; the notebooks install `emoji`, `gensim` and `gradio` themselves when they are missing. On your own machine, use `pip install -r requirements.txt` instead.

**3. Run them in order.** Every file a notebook needs is already in `data/` or `results/`, so any notebook can also be run on its own.

| # | Notebook | What it does | Main outputs |
| --- | --- | --- | --- |
| 02 | `02_data_split.ipynb` | Downloads the original CSV, keeps the 5 emotions, removes duplicates and splits 70/15/15 (stratified, seed 42) | `data/train.csv`, `validation.csv`, `test.csv` |
| 03 | `03_preprocessing.ipynb` | Arabic cleaning, stop words (negations kept), tokenizer fitted on train only, padding to 64 | `data/*_clean.csv`, `sequences.npz`, `tokenizer.json` |
| 04 | `04_embeddings.ipynb` | Downloads AraVec (Twitter, CBOW, 100 dimensions, about 1 GB) and builds the 20,000 × 100 embedding matrix | `data/embedding_matrix.npz` |
| 05 | `05_model_training.ipynb` | The paper's BiLSTM, trained 3 times (seeds 42, 43, 44); best epoch by validation accuracy | models in `MyDrive/dl_project/models`, `results/original_*` |
| 06 | `06_baseline_evaluation.ipynb` | The course baseline (one LSTM layer, 3 seeds) and TF-IDF + logistic regression, validation only | `results/baseline_*`, `results/tfidf_*` |
| 07 | `07_final_test_and_analysis.ipynb` | The one-time test run, the results table, confusion matrices, error analysis, and the bonus model on the test set | `results/final_results_table.md`, `results/test_*`, `results/bonus_test_*` |
| 08 | `08_bonus_fusion.ipynb` | Bonus: late fusion of the BiLSTM and the character TF-IDF model, validation only | `results/bonus_fusion_*` |
| 09 | `09_bonus_paper_dataset.ipynb` | Bonus: the original and the modified model on the paper's Indonesian dataset, 10-fold cross-validation | `results/bonus_paper_dataset/` |
| 10 | `10_demo.ipynb` | Demo app (Gradio): same preprocessing as training, checked against `sequences.npz`, then a text box that shows the emotion probabilities | `results/demo_examples.csv` |

Where each notebook reads and writes:
- **02** downloads the dataset itself. It writes into the Colab working folder (`data/processed/`, `stats/`, `figures/`); the repository keeps these files in `data/` and `results/`.
- **03, 08 and 09** read their inputs from this repository on GitHub and end by downloading a zip of their outputs; the files in the zip go into `data/` and `results/`.
- **04 and 05** look for `data/` in the working folder, so start them with `%cd /content/drive/MyDrive/dl_project/arabic-tweet-emotion-bilstm` (after mounting Drive).
- **06, 07 and 10** find the repository and the models on Drive by themselves.
- **08** reads the models from `MyDrive/models`; change `YASSIN_MODELS_DIR` in its first code cell to `/content/drive/MyDrive/dl_project/models` if that is where yours are.
- **09** also needs the Indonesian FastText model of the dataset's authors (`Fastext_model_tweet.bin`, about 860 MB; the download link is in the README of https://github.com/meisaputri21/Indonesian-Twitter-Emotion-Dataset) at `MyDrive/dl_project/indonesian/Fastext_model_tweet.bin`. It saves each fold to Drive as it finishes, so it continues where it stopped if Colab disconnects.

**The test set is used once.** Only notebook 07 scores the test set. Its predictions are saved (`results/test_predictions.csv`, and `results/test_predictions_modified.csv` for the bonus model), and running notebook 07 again reuses them instead of predicting again. With `DRY_RUN = True` in its first code cell, notebook 07 runs the same analysis on the validation set instead.

## Results

Test set (950 tweets). For the neural models: mean ± sample standard deviation over 3 runs (seeds 42, 43, 44).

| Model | Accuracy (%) | Macro-F1 (%) |
| --- | --- | --- |
| Paper: BiLSTM on Indonesian tweets (10-fold CV, validation accuracy) | 70.83 | — |
| **Ours: BiLSTM (the paper's model)** | **73.86 ± 1.23** | **74.39 ± 1.09** |
| Ours: LSTM baseline (course) | 71.54 ± 0.24 | 71.74 ± 0.41 |
| Ours: TF-IDF words + logistic regression | 69.79 | 70.24 |
| Ours: TF-IDF character n-grams + logistic regression | 73.16 | 73.42 |
| Bonus: BiLSTM + TF-IDF characters (late fusion) | 75.79 ± 0.96 | 76.15 ± 0.80 |

The paper's number is a 10-fold validation accuracy on a different dataset, so it is not directly comparable with our test results. The full analysis is in `report/Sections_5_6_Results_and_Discussion.pdf`.

**Bonus (late fusion).** The modified model averages the BiLSTM's class probabilities with those of the character TF-IDF model (weight 0.5 each, fixed in advance). It was chosen on validation (75.68 ± 1.28 → 76.84 ± 1.00) and then scored on the test set once (73.86 ± 1.23 → 75.79 ± 0.96, +1.93 points); it is better in all 3 runs on both. On the paper's own dataset, with the paper's 10-fold evaluation, our BiLSTM reaches 69.73 ± 2.67 and the modified model 70.39 ± 2.79, against the paper's 70.83, so we do not claim to beat the paper. Details in `report/Section 8 — Bonus.pdf`.

**Demo.** Notebook 10 opens a Gradio app: type an Arabic tweet and it shows the cleaned text the model sees, the words it has never seen, and the probability of each emotion (BiLSTM, seed 42).
