"""Measure robustness to one-pixel translations on sklearn's digits dataset."""
import json
from pathlib import Path

import numpy as np
from sklearn.datasets import load_digits
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from threadpoolctl import threadpool_limits


def views(x):
    padded = np.pad(x, ((0, 0), (1, 1), (1, 1)))
    return {name: padded[:, 1-r:9-r, 1-c:9-c].reshape(len(x), 64)
            for name, r, c in [('clean', 0, 0), ('left', 0, -1),
                               ('right', 0, 1), ('up', -1, 0), ('down', 1, 0)]}


def run():
    data = load_digits()
    train, test = train_test_split(np.arange(len(data.target)), test_size=0.2,
                                   random_state=42, stratify=data.target)
    assert not np.intersect1d(train, test).size
    x = data.images / 16.0
    a, b = views(x[train]), views(x[test])
    y, truth = data.target[train], data.target[test]
    results = {}
    scores = []
    for name, model in [('majority', DummyClassifier(strategy='most_frequent')),
                        ('plain', LogisticRegression(max_iter=2000)),
                        ('augmented', LogisticRegression(max_iter=2000))]:
        if name == 'augmented':
            # Keep the total training weight equal to the clean-only run.
            model.fit(np.concatenate(list(a.values())), np.tile(y, len(a)),
                      sample_weight=np.full(len(y)*len(a), 1/len(a)))
        else:
            model.fit(a['clean'], y)
        pred = np.stack([model.predict(z) for z in b.values()])
        correct = pred == truth
        shifted = correct[1:].mean(axis=0)
        scores.append(shifted)
        confusion = np.bincount((10*truth + pred[1:]).ravel(), minlength=100).reshape(10, 10)
        np.fill_diagonal(confusion, 0)
        i, j = np.unravel_index(confusion.argmax(), confusion.shape)
        results[name] = dict(zip(b, correct.sum(axis=1).tolist()))
        results[name].update(shift_pct=round(float(100*shifted.mean()), 2),
                             all_five=int(correct.all(axis=0).sum()),
                             top_error=[int(i), int(j), int(confusion[i, j])],
                             errors_by_digit=confusion.sum(axis=1).tolist(),
                             shifted_trials_by_digit=(4*np.bincount(truth)).tolist())
    # Resample original images, keeping the four derived views together.
    delta = scores[2] - scores[1]
    boot = np.random.default_rng(42).choice(delta, (10000, len(test))).mean(axis=1)
    results.update(train=len(train), test=len(test),
                   gain_pp=round(float(delta.mean()*100), 2),
                   paired_ci95_pp=np.percentile(100*boot, [2.5, 97.5]).round(2).tolist())
    return results


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        report = run()
    output = json.dumps(report, indent=2) + '\n'
    Path(__file__).with_name('results.json').write_text(output, encoding='utf-8')
    print(output)
