# Fake News Detection System
NLP + Machine Learning classifier with a Flask web app.
Best model: SVM (test F1 0.9887)

## Run
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5000

## Dataset
Kaggle "Fake and Real News Dataset" (not included): put Fake.csv and True.csv in dataset/.

## Limitations
Classifies writing patterns, not facts. Trained mostly on US news from 2015-2018.
Short headlines and other regions may be classified poorly.
