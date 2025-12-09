# 🗣️ Language Identification (English, Hindi, Nepali)

This project is a simple **NLP text classification system** that identifies whether a given text is **English**, **Hindi**, or **Nepali**.
It uses **Scikit-learn**, **Naive Bayes**, and **CountVectorizer**—making it perfect for beginners learning Natural Language Processing.

---

## 🚀 Features

* Detects language from user-entered text
* Supports **English**, **Hindi**, and **Nepali**
* Uses a custom text dataset
* Easy to train and test
* Beginner-friendly code
* Works completely offline (no API required)

---

## 📂 Project Structure

```
Language_identifier/
│── data/
│   └── dataset.csv
│
│── model/
│   ├── train_model.py
│   └── predict.py
│
│── requirements.txt
└── README.md
```

---

## 📦 Requirements

Install all dependencies:

```bash
pip install -r requirements.txt
```

### Dependencies used

* scikit-learn
* pandas
* numpy
* joblib

---

## 📊 Dataset

The dataset file is located at:

```
data/dataset.csv
```

It contains example sentences in three languages:

```
Namaste, kasto chhau?,Nepali
I need help,English
Mera bhai,Hindi
```

You can expand the dataset for better accuracy.

---

## 🧠 How It Works

1. **CountVectorizer** converts text into numerical vectors.
2. **Naive Bayes Classifier** learns text patterns for each language.
3. The trained model predicts which language the text belongs to.

---

## 🏋️ Train the Model

From the project root folder, run:

```bash
python model/train_model.py
```

This will generate:

* `language_model.pkl` — the trained model
* `vectorizer.pkl` — the fitted CountVectorizer

---

## 🔍 Predict Language (User Input)

Run the prediction script:

```bash
python model/predict.py
```

Example output:

```
Enter text: Namaste, kasto chhau?
Predicted Language: Nepali

Enter text: I need help
Predicted Language: English

Enter text: Mera bhai
Predicted Language: Hindi
```

Type **exit** to stop.

---

## 🛠️ Improvements (Optional)

You can improve the project by adding:

* More sentences for better accuracy
* TF-IDF Vectorizer instead of CountVectorizer
* A web API using Flask or FastAPI
* A GUI for desktop
* Deep learning approaches (BERT, XLM-Roberta)

---

## 📄 License

This project is open-source and free to use for educational purposes.
