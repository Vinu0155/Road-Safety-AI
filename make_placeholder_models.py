# -*- coding: utf-8 -*-
"""
Creates PLACEHOLDER models so the app can run end-to-end when the real trained
models are missing.

    abnormalevent.h5   (Accident Detection)
    model.h5           (Speed Breaker Detection)
    Model2.h5          (Crowd Detection)  -> only if you pass --all

IMPORTANT
---------
These files are UNTRAINED. They have the same input (64x64 grayscale) and output
(2 classes) as the real models, so the app loads and plays videos normally, but
they always report "Not Detected". They are for testing the app only.
For real detection (and for your viva/demo) use the real trained models:
  - run Train_FDD_accident.py / Train_FDD_speed.py / Train_FDD_crowd.py on your
    dataset, or copy the original .h5 files from your project source.

Usage (put this file in the same folder as app.py):
    python make_placeholder_models.py            # creates only the missing ones
    python make_placeholder_models.py --force    # overwrite existing files too
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))

try:
    from tensorflow import keras  # type: ignore
except Exception:
    import keras  # type: ignore  (fallback)

layers = keras.layers

TARGETS = ["abnormalevent.h5", "model.h5"]
if "--all" in sys.argv:
    TARGETS.append("Model2.h5")
FORCE = "--force" in sys.argv


def build_model():
    inp = keras.Input(shape=(64, 64, 1))
    x = layers.Conv2D(8, (3, 3), activation="relu")(inp)
    x = layers.MaxPooling2D((2, 2))(x)
    x = layers.Conv2D(16, (3, 3), activation="relu")(x)
    x = layers.MaxPooling2D((2, 2))(x)
    x = layers.Flatten()(x)
    # Tiny weights + bias favouring class 0 -> output is always "normal"
    # (no accident / no speed breaker), so no false alerts are triggered.
    out = layers.Dense(
        2,
        activation="softmax",
        kernel_initializer=keras.initializers.RandomNormal(stddev=0.001),
        bias_initializer=keras.initializers.Constant([2.0, -2.0]),
    )(x)
    return keras.Model(inp, out)


def main():
    for name in TARGETS:
        path = os.path.join(BASE, name)
        if os.path.exists(path) and not FORCE:
            print("[skip]    %s already exists (use --force to overwrite)" % name)
            continue
        build_model().save(path)
        print("[created] %s  (PLACEHOLDER - untrained)" % name)
    print("\nDone. Now run: python app.py")


if __name__ == "__main__":
    main()
