import numpy as np
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer

def analyze(records, n_clusters):
    if not records or len({r['id'] for r in records}) != len(records):
        raise ValueError('Nonempty input with unique message IDs is required')
    unique = {}
    for row in records:
        text = ' '.join(row['text'].lower().split())
        if text:
            unique.setdefault(text, []).append(row['id'])
    texts = list(unique)
    if not 1 <= n_clusters <= len(texts):
        raise ValueError('Invalid number of clusters')
    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(texts)
    model = KMeans(n_clusters=n_clusters, n_init=10, random_state=42).fit(matrix)
    terms = vectorizer.get_feature_names_out()
    distances = model.transform(matrix)
    clusters = []
    for label in sorted(set(model.labels_.tolist())):
        indices = np.flatnonzero(model.labels_ == label)
        representative = int(indices[np.argmin(distances[indices, label])])
        clusters.append({'cluster': label, 'top_terms': terms[np.argsort(model.cluster_centers_[label])[-5:][::-1]].tolist(),
                         'unique_messages': len(indices), 'message_ids': [i for idx in indices for i in unique[texts[idx]]],
                         'representative': {'text': texts[representative], 'ids': unique[texts[representative]]}})
    return {'input_messages': len(records), 'unique_nonempty_messages': len(texts), 'clusters': clusters}

def run(data):
    products = sorted({r['product'] for r in data['messages']})
    return {'dataset': data['dataset'], 'products': {p: analyze([r for r in data['messages'] if r['product'] == p], data['n_clusters']) for p in products}}
