# What does a one-pixel shift cost a digit classifier?

A logistic regression model correctly read **344 of 360** handwritten digits. Only **16** stayed correct in every position when I moved each digit one pixel left, right, up and down. Training on those translations raised that count to **154**, at the cost of 24 fewer correct predictions on the original images.

[Experiment](study.py) · [Raw counts and uncertainty estimates](results.json) · [UCI Optical Recognition of Handwritten Digits](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits)

## Results

| Training strategy | Original accuracy | Shifted accuracy | Correct in all five positions |
| --- | ---: | ---: | ---: |
| Always predict the most frequent training label | 10.00% | 10.00% | 36/360 |
| Logistic regression on originals | 95.56% | 41.32% | 16/360 |
| Logistic regression with translations | 88.89% | 74.58% | 154/360 |

The majority predictor always guesses 1. Its stable predictions explain why it beats the plain classifier on the all-five count despite poor accuracy.

**Shifted accuracy gained 33.26 percentage points** (paired bootstrap 95% interval 30.07 to 36.46). Original accuracy lost 6.67 points. For a scanner that reliably centers digits, the original model may be preferable. I'd measure how often real scans arrive off-center before choosing.

## Where it still fails

| Direction | Original training | Augmented training |
| --- | ---: | ---: |
| Left | 155/360 | 289/360 |
| Right | 156/360 | 282/360 |
| Up | 136/360 | 243/360 |
| Down | 148/360 | 260/360 |

Upward shifts were hardest for both models. Across the four shifts, errors on **6** fell from 98 to 16 out of 144. Errors on **1** rose from 71 to 79 out of 144. The most common remaining confusion was **8 → 1**, with 29 cases. A useful follow-up would compare cropped shifts against translations on a larger canvas to isolate the effect of losing edge pixels.

## Experimental design

- Use the 1,797 grayscale 8×8 images in scikit-learn's `load_digits`. Divide pixel values by 16. Split by image before generating variants, stratified by label with seed 42. Train on 1,437 images and hold out 360.
- Shift by one pixel with zero padding and clip to the original frame. Each model sees the same 360 originals and 1,440 shifted evaluation views.
- Keep logistic regression settings fixed. Give each of the five training views weight 0.2 so total training weight stays constant.
- Bootstrap 10,000 paired samples of the 360 original images. Keep all four shifts together. The interval captures test-image sampling variation for these fitted models only.

This is a controlled stress test on a single split. Training and evaluation use the same shift types. The split does not enforce writer separation, and the results cannot establish performance on new writers or phone photos.

## Reproduce

Run from this directory with Python 3.12 in a fresh virtual environment.

```sh
python -m pip install numpy==2.3.5 scipy==1.17.0 scikit-learn==1.8.0 threadpoolctl==3.6.0
python study.py
git diff -- results.json
```

The script rewrites the local results file. Two runs on Python 3.12.16 produced identical output. Numerical differences are possible across platforms.
