# Fake News Detection System

## Description
This is a Machine Learning-based Fake News Detection System developed using Python. It predicts whether a news article is Fake or True using the Passive Aggressive Classifier and TF-IDF Vectorizer.

## Features
- Fake/True News Prediction
- Confidence Percentage
- Attractive Tkinter GUI
- Prediction History
- Date & Time Display

## Technologies Used
- Python
- Tkinter
- Scikit-learn
- Pandas
- Joblib

## Dataset

The dataset is not included in this repository because of GitHub file size limits.

Download the dataset from:

https://www.kaggle.com/datasets/clmentbisaillon/fake-and-real-news-dataset

After downloading:

1. Create a folder named `news.csv`
2. Copy `Fake.csv` and `True.csv` into the folder.

Project structure:

```
Fake News Detection/
│
├── news.csv/
│   ├── Fake.csv
│   └── True.csv
│
├── fake_news_detection.py
├── gui.py
├── model.py
├── model.pkl
├── tfidf.pkl
├── logo.png
├── requirements.txt
└── README.md
```

## How to Run

Install dependencies:

```
pip install -r requirements.txt
```

Run:

```
python gui.py
```