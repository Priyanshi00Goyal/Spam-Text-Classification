# 🔴 REDLINE — SMS Spam & Text Classification

> **An ML-powered SMS threat detector that classifies text messages as Spam or Ham (Legitimate).**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://spam-text-classification-priyanshi.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)

## 📌 Overview

**REDLINE** is a machine learning project that detects potentially unwanted SMS messages using Natural Language Processing (NLP).

The application analyzes message text and predicts whether a message is **Spam** or **Ham**. It combines text preprocessing, TF-IDF feature extraction, and a Multinomial Naive Bayes classifier in an interactive web application.

Built as part of my classical machine learning portfolio, this project demonstrates the complete workflow from dataset exploration and model training to evaluation and deployment.

🔗 **Live Application:** [Try REDLINE here](https://spam-text-classification-priyanshi.streamlit.app/)

## ✨ Features

- **SMS Threat Scanner:** Enter a message and classify it as Spam or Ham.
- **Example Messages:** Test the classifier with sample messages.
- **Prediction Confidence:** View the model's prediction confidence and class probabilities when available in the application.
- **Model Analytics:** Explore model evaluation results and performance insights.
- **Interactive Dashboard:** A dark, cybersecurity-inspired interface with red alert accents.
- **Machine Learning Pipeline:** Uses TF-IDF vectorization and Multinomial Naive Bayes.
- **Saved Model Artifacts:** Loads the trained classifier and vectorizer for predictions without retraining on each app launch.
- **Notebook-Based Workflow:** Includes data analysis, visualization, model training, and evaluation in Jupyter Notebook.

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas & NumPy | Data handling and numerical operations |
| Scikit-learn | Model training, feature extraction, and evaluation |
| TF-IDF | Converts text messages into numerical features |
| Multinomial Naive Bayes | SMS classification algorithm |
| Matplotlib & Seaborn | Data visualization |
| Streamlit | Interactive web application |
| Joblib / Pickle | Saving and loading trained model artifacts |
| Jupyter Notebook | Exploratory data analysis and experimentation |

## 🧠 Machine Learning Workflow

1. **Data Collection:** Load the SMS Spam Collection dataset.
2. **Data Exploration:** Inspect labels, message distribution, missing values, duplicates, and message lengths.
3. **Data Cleaning:** Remove duplicate or invalid records and standardize the target labels.
4. **Exploratory Data Analysis:** Visualize the distribution of spam and legitimate messages.
5. **Text Feature Extraction:** Transform messages into numerical features using TF-IDF with unigrams and bigrams.
6. **Model Training:** Train a Multinomial Naive Bayes classifier with `alpha=0.5`.
7. **Model Evaluation:** Evaluate classification performance and generate a confusion matrix.
8. **Model Persistence:** Save the trained classifier and TF-IDF vectorizer.
9. **Deployment:** Integrate the saved artifacts into a Streamlit application.

## 📊 Dataset

This project uses the **SMS Spam Collection** dataset from the UCI Machine Learning Repository.

- **Source:** [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms%2Bspam%2Bcollection)
- **Original dataset size:** 5,574 SMS messages
- **Target labels:** `ham` and `spam`
- **Input:** SMS message text
- **Output:** Predicted message category

The dataset contains real SMS messages labeled as legitimate or spam. The notebook performs cleaning and analysis before model training.

## 📈 Model Evaluation

The model evaluation workflow includes:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

The evaluation results are saved in `outputs/evaluation_results.csv`.

These metrics help assess the classifier's performance, particularly its ability to distinguish spam from legitimate messages. Recall and precision are especially important because false positives can flag legitimate messages, while false negatives can allow spam messages to pass through.

*Note: Consult the saved evaluation results and notebook outputs for the actual measured scores.*

## 📁 Project Structure

```text
Spam-Text-Classification/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── raw/
│       ├── SMSSpamCollection
│       ├── sms-spam-collection.zip
│       └── readme
│
├── models/
│   ├── spam_classifier.pkl
│   └── tfidf_vectorizer.pkl
│
├── notebooks/
│   └── spam_text_classification.ipynb
│
└── outputs/
    └── evaluation_results.csv
```

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Priy anshi00Goyal/Spam-Text-Classification.git
cd Spam-Text-Classification
```

**Important:** Replace the spaced username in the clone command with your actual GitHub username, `Priyanshi00Goyal`, if necessary.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at `http://localhost:8501`.

## 🔍 Try It Out

1. Open the [REDLINE live application](https://spam-text-classification-priyanshi.streamlit.app/).
2. Navigate to the SMS Threat Scanner.
3. Enter a message or select an example.
4. Run the scan.
5. Review the predicted category and available confidence information.
6. Explore the analytics and system information pages.

## ⚠️ Limitations

- Predictions depend on the patterns represented in the training dataset.
- Unusual wording, new spam techniques, or messages in unsupported languages may reduce accuracy.
- Prediction confidence is a model output, not a guarantee that a message is safe or malicious.
- The application is an educational demonstration and should not be treated as a complete security solution.

## 🚀 Future Improvements

- Expand the dataset with newer spam patterns.
- Evaluate additional classical machine learning algorithms.
- Improve multilingual message handling.
- Add more detailed error analysis and model comparisons.

## 👩‍💻 Author

**Priyanshi Goyal**

B.Tech Computer Science & Engineering | Machine Learning & Software Development

- **GitHub:** [Priyanshi00Goyal](https://github.com/Priy anshi00Goyal)
- **LinkedIn:** [Priyanshi Goyal](https://www.linkedin.com/in/priyanshi-goyal-a72b42379/)
- **Live Project:** [REDLINE — SMS Threat Detector](https://spam-text-classification-priyanshi.streamlit.app/)

## 📄 License

This project is intended for educational and portfolio purposes. A formal license can be added to the repository if the project is distributed for reuse.

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python, machine learning, and a focus on practical NLP applications.**

- GitHub: [Priyanshi00Goyal](https://github.com/Priyanshi00Goyal)

---

Built as a classical machine learning and NLP project.
