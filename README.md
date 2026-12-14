# 🔴 REDLINE | SMS Threat Detector

An ML-powered SMS spam detection application that classifies text messages as **Spam** or **Ham (Legitimate)** using Natural Language Processing (NLP), TF-IDF feature extraction, and a Multinomial Naive Bayes classifier.

## ✨ Features

- **Instant SMS scanning** — classify custom text messages.
- **Spam confidence scores** — view the model's predicted class probabilities.
- **Model analytics** — explore evaluation metrics and performance.
- **Text preprocessing** — convert messages into numerical features with TF-IDF.
- **Saved model artifacts** — load the trained classifier and vectorizer without retraining.
- **Interactive dashboard** — a dark, cybersecurity-inspired Streamlit interface.
- **Jupyter notebook** — explore data cleaning, analysis, training, and evaluation.

## 🧠 Machine Learning Pipeline

1. Load the SMS Spam Collection dataset.
2. Inspect and clean the data.
3. Explore class distribution and message lengths.
4. Split the dataset into training and testing sets.
5. Transform messages using TF-IDF with unigrams and bigrams.
6. Train a Multinomial Naive Bayes classifier.
7. Evaluate performance and save the model and vectorizer.
8. Use the saved artifacts to classify messages in the app.

## 📊 Evaluation Results

| Metric | Score |
|---|---:|
| Accuracy | 97.49% |
| Precision | 100.00% |
| Spam Recall | 80.15% |
| F1-score | 88.98% |

These scores reflect the notebook's evaluation run. Precision and recall describe different aspects of spam detection; the model can still miss some spam messages.

## 🛠️ Tech Stack

- Python
- Pandas and NumPy
- Scikit-learn
- TF-IDF Vectorization
- Multinomial Naive Bayes
- Matplotlib and Seaborn
- Streamlit
- Jupyter Notebook
- Joblib

## 📁 Project Structure

```text
Spam-Text-Classification/
├── app.py
├── requirements.txt
├── .gitignore
├── data/
│   └── raw/
│       ├── SMSSpamCollection
│       ├── sms-spam-collection.zip
│       └── readme
├── models/
│   ├── spam_classifier.pkl
│   └── tfidf_vectorizer.pkl
├── notebooks/
│   └── spam_text_classification.ipynb
└── outputs/
    └── evaluation_results.csv
```

## 📚 Dataset

**SMS Spam Collection**

- Source: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)
- Size: 5,574 labeled SMS messages
- Classes: ham and spam

The dataset is used for educational and machine learning experimentation.

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Priyanshi00Goyal/Spam-Text-Classification.git
cd Spam-Text-Classification
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Launch the app

```bash
streamlit run app.py
```

## ☁️ Deployment

This application can be deployed using [Streamlit Community Cloud](https://share.streamlit.io/).

Select this repository, use the `main` branch, and set `app.py` as the main file.

## 👩‍💻 Author

**Priyanshi Goyal**

- GitHub: [Priyanshi00Goyal](https://github.com/Priyanshi00Goyal)

---

Built as a classical machine learning and NLP project.
