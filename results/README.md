# results

Every file here is written by one notebook. The prefix of the file name tells you the notebook.

| Notebook | Owner | Files |
|---|---|---|
| 02 Data split | Rawan | `class_distribution.*`, `tweet_length*`, `cleaning_log.csv`, `split_class_counts.csv` |
| 03 Preprocessing | Salma | `preprocessing_*` |
| 04 Embeddings | Kordy | `embedding_*`, `nearest_words.csv` |
| 05 Model training | Yassin | `original_*` |
| 06 Baseline and validation | Mahmoud | `baseline_*`, `tfidf_lr_*`, `validation_summary.csv`, `yassin_models_validation_check.csv` |
| 07 Final test and analysis | Mahmoud | `final_results_table.*`, `test_*`, `per_class_*`, `confusion_*`, `most_confused_pairs.csv`, `misclassified_tweets.csv`, `accuracy_by_unseen_words.csv`, `bonus_test_*`, folder `dry_run/` |
| 08 Bonus: late fusion | Salma | `bonus_fusion_*` |
| 09 Bonus: paper's dataset | Salma | folder `bonus_paper_dataset/` |
| 10 Demo | Malak | `demo_examples.csv` |

## 02 Data split (Rawan)
| File | What it holds |
|---|---|
| `cleaning_log.csv` | Rows left after each cleaning step (10,065 → 6,331) |
| `class_distribution.csv` / `.png` | Tweets per emotion |
| `tweet_length_stats.csv`, `tweet_length.png` | Tweet length in words and characters |
| `split_class_counts.csv` | Tweets per emotion in train / validation / test (4,431 / 950 / 950) |

## 03 Preprocessing (Salma)
| File | What it holds |
|---|---|
| `preprocessing_stats.csv` | Stop-word counts, empty tweets after cleaning, sequence lengths, share of unseen words per split |
| `preprocessing_examples.csv` | Tweets before and after cleaning |

## 04 Embeddings (Kordy)
| File | What it holds |
|---|---|
| `embedding_coverage.csv` | How many of the 19,999 words have an AraVec vector |
| `embedding_missing_words.csv` | Words with no AraVec vector |
| `nearest_words.csv` | Closest AraVec words to a few emotion words (sanity check) |

## 05 Model training (Yassin)
| File | What it holds |
|---|---|
| `original_summary.csv` | Best epoch and validation accuracy for seeds 42, 43, 44 |
| `original_seed42/43/44_history.csv` | Accuracy and loss for every epoch |
| `original_curves.png` | Training curves of the three runs |

## 06 Baseline and validation (Mahmoud)
| File | What it holds |
|---|---|
| `baseline_summary.csv`, `baseline_seed42/43/44_history.csv`, `baseline_curves.png`, `baseline_hardware_and_time.json` | LSTM baseline: summary, history of every epoch, curves, training time |
| `tfidf_lr_validation_tuning.csv`, `tfidf_lr_config.json` | TF-IDF + logistic regression: C chosen on validation |
| `validation_summary.csv` | BiLSTM vs. baseline on validation, mean ± std |
| `yassin_models_validation_check.csv` | Yassin's saved models reloaded: same validation accuracy |

## 07 Final test and analysis (Mahmoud)
| File | What it holds |
|---|---|
| `final_results_table.csv` / `.md` | Main table: paper vs. our models on the test set |
| `test_scores_per_run.csv` | Test accuracy and F1 of every run |
| `test_predictions.csv` | Every model's prediction for every test tweet |
| `per_class_bilstm.csv`, `per_class_baseline.csv`, `per_class_f1_all_models.*` | Precision, recall and F1 per emotion |
| `confusion_bilstm*`, `confusion_baseline*` | Confusion matrices (3 runs added together) |
| `most_confused_pairs.csv` | Emotions mixed up most often |
| `misclassified_tweets.csv` | Test tweets the BiLSTM got wrong |
| `accuracy_by_unseen_words.csv` | Test accuracy by share of words never seen in training |
| `test_predictions_modified.csv` | The bonus model's prediction for every test tweet (made once, then reused) |
| `bonus_test_with_without.csv` / `.md` | Bonus: original vs. modified model on the test set |
| `bonus_test_per_class_f1.csv` | Bonus: F1 per emotion on the test set, original vs. modified |
| `dry_run/` | Same analysis on validation, run before the one-time test (notebook 08 reads it) |

## 08 Bonus: late fusion (Salma), validation set
| File | What it holds |
|---|---|
| `bonus_fusion_by_seed.csv` | BiLSTM alone vs. fusion, per seed |
| `bonus_fusion_weights.csv` | Fusion accuracy for weights 0.3 to 0.7 |
| `bonus_fusion_by_unseen_words.csv` | Gain by share of unseen words |

## 09 Bonus: paper's dataset (Salma), folder `bonus_paper_dataset/`
Indonesian Twitter Emotion Dataset (4,401 tweets), 10-fold cross-validation like the paper.

| File | What it holds |
|---|---|
| `bonus_paper_dataset_summary.csv` | Paper vs. our BiLSTM vs. fusion, mean ± std over 10 folds |
| `bonus_paper_dataset_folds.csv` | Scores of every fold |
| `bonus_paper_dataset_history_fold1…10.csv` | Accuracy and loss for every epoch, one file per fold |

## 10 Demo (Malak)
| File | What it holds |
|---|---|
| `demo_examples.csv` | The example tweets of the demo app: one per emotion and one with a negation, all from the validation set |
