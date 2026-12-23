import os, json, pickle
from flask import Flask, render_template, request, jsonify
from preprocess import clean_text

HERE = os.path.dirname(os.path.abspath(__file__))
def path(name):
    return os.path.join(HERE, 'models', name)

with open(path('best_model.pkl'), 'rb') as f:
    model = pickle.load(f)
with open(path('tfidf_vectorizer.pkl'), 'rb') as f:
    vectorizer = pickle.load(f)
with open(path('stats.json')) as f:
    stats = json.load(f)

app = Flask(__name__)

def analyze(text):
    words = clean_text(text).split()
    vocab = vectorizer.vocabulary_
    known = [w for w in dict.fromkeys(words) if w in vocab][:150]
    if not known:
        return {'error': 'No recognisable words. Please enter English news text.'}
    # Remove one word at a time and see how much the score changes
    versions = [' '.join(words)] + [' '.join(x for x in words if x != w) for w in known]
    proba = model.predict_proba(vectorizer.transform(versions))
    k = int(proba[0].argmax())
    effects = [(w, float(proba[0][k] - proba[i + 1][k])) for i, w in enumerate(known)]
    support = sorted([e for e in effects if e[1] > 0], key=lambda e: -e[1])[:8]
    label = 'REAL' if model.classes_[k] == 1 else 'FAKE'
    return {'label': label, 'confidence': round(float(proba[0][k]) * 100, 1),
            'words': [[w, round(v * 100, 2)] for w, v in support], 'count': len(words)}

@app.route('/')
def home():
    return render_template('index.html', stats=stats)

@app.route('/predict', methods=['POST'])
def predict():
    text = (request.get_json(silent=True) or {}).get('text', '')
    return jsonify(analyze(text))

if __name__ == '__main__':
    app.run(debug=False)
