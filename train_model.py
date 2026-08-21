"""
train_model.py
==============
ResNet-50 Transfer Learning - Tomato Disease Classification
PlantVillage Dataset (10 classes)

Usage:
    python train_model.py --data_dir /path/to/PlantVillage/tomato
"""

import os
import argparse
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix

import tensorflow as tf
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.layers import (
    GlobalAveragePooling2D, Dense, Dropout, Input
)
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import (
    ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
)
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# ── Constants ─────────────────────────────────────────────────────────────────
IMG_SIZE    = (224, 224)
BATCH_SIZE  = 32
EPOCHS_HEAD = 20       # train classification head only
EPOCHS_FINE = 30       # fine-tune top layers
NUM_CLASSES = 10

CLASS_NAMES = [
    "Tomato_Bacterial_Spot",
    "Tomato_Early_Blight",
    "Tomato_Late_Blight",
    "Tomato_Leaf_Mold",
    "Tomato_Septoria_Leaf_Spot",
    "Tomato_Spider_Mites",
    "Tomato_Target_Spot",
    "Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato_Mosaic_Virus",
    "Tomato_Healthy",
]


# ── Data Generators ───────────────────────────────────────────────────────────
def get_generators(data_dir):
    train_datagen = ImageDataGenerator(
        rescale=1.0 / 255,
        validation_split=0.15,
        horizontal_flip=True,
        vertical_flip=True,
        rotation_range=20,
        zoom_range=0.2,
        width_shift_range=0.1,
        height_shift_range=0.1,
        brightness_range=[0.8, 1.2],
    )

    val_datagen = ImageDataGenerator(
        rescale=1.0 / 255,
        validation_split=0.15,
    )

    train_gen = train_datagen.flow_from_directory(
        data_dir,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode="categorical",
        subset="training",
        shuffle=True,
        seed=42,
    )

    val_gen = val_datagen.flow_from_directory(
        data_dir,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode="categorical",
        subset="validation",
        shuffle=False,
        seed=42,
    )

    return train_gen, val_gen


# ── Model Builder ─────────────────────────────────────────────────────────────
def build_model():
    base = ResNet50(
        include_top=False,
        weights="imagenet",
        input_tensor=Input(shape=(224, 224, 3)),
    )
    base.trainable = False          # freeze base initially

    x = base.output
    x = GlobalAveragePooling2D()(x)
    x = Dropout(0.5)(x)
    x = Dense(256, activation="relu")(x)
    output = Dense(NUM_CLASSES, activation="softmax")(x)

    model = Model(inputs=base.input, outputs=output)
    return model, base


# ── Training ──────────────────────────────────────────────────────────────────
def train(data_dir, save_path="model/plant_disease_model.h5"):
    os.makedirs(os.path.dirname(save_path), exist_ok=True)

    train_gen, val_gen = get_generators(data_dir)

    model, base = build_model()

    # ── Phase 1: Train classification head ────────────────────────────────────
    model.compile(
        optimizer=Adam(learning_rate=1e-3),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    print("\n=== Phase 1: Training classification head ===")
    callbacks_phase1 = [
        EarlyStopping(patience=10, restore_best_weights=True, monitor="val_accuracy"),
        ModelCheckpoint(save_path, save_best_only=True, monitor="val_accuracy"),
        ReduceLROnPlateau(factor=0.2, patience=5, min_lr=1e-6),
    ]
    history1 = model.fit(
        train_gen,
        validation_data=val_gen,
        epochs=EPOCHS_HEAD,
        callbacks=callbacks_phase1,
    )

    # ── Phase 2: Fine-tune top 30 layers ──────────────────────────────────────
    for layer in base.layers[-30:]:
        layer.trainable = True

    model.compile(
        optimizer=Adam(learning_rate=1e-4),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    print("\n=== Phase 2: Fine-tuning top 30 layers ===")
    callbacks_phase2 = [
        EarlyStopping(patience=10, restore_best_weights=True, monitor="val_accuracy"),
        ModelCheckpoint(save_path, save_best_only=True, monitor="val_accuracy"),
        ReduceLROnPlateau(factor=0.2, patience=5, min_lr=1e-7),
    ]
    history2 = model.fit(
        train_gen,
        validation_data=val_gen,
        epochs=EPOCHS_FINE,
        callbacks=callbacks_phase2,
    )

    # ── Plot training history ──────────────────────────────────────────────────
    plot_history(history1, history2)

    # ── Evaluate on validation set ─────────────────────────────────────────────
    evaluate(model, val_gen)

    print(f"\nModel saved to: {save_path}")
    return model


# ── Evaluation ────────────────────────────────────────────────────────────────
def evaluate(model, val_gen):
    val_gen.reset()
    preds = model.predict(val_gen, verbose=1)
    y_pred = np.argmax(preds, axis=1)
    y_true = val_gen.classes

    print("\nClassification Report:")
    print(classification_report(y_true, y_pred, target_names=CLASS_NAMES))

    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(12, 10))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
                xticklabels=CLASS_NAMES, yticklabels=CLASS_NAMES)
    plt.title("Confusion Matrix")
    plt.ylabel("True Label")
    plt.xlabel("Predicted Label")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("model/confusion_matrix.png", dpi=150)
    plt.close()
    print("Confusion matrix saved to model/confusion_matrix.png")


def plot_history(*histories):
    acc, val_acc, loss, val_loss = [], [], [], []
    for h in histories:
        acc     += h.history["accuracy"]
        val_acc += h.history["val_accuracy"]
        loss    += h.history["loss"]
        val_loss+= h.history["val_loss"]

    epochs = range(1, len(acc) + 1)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    ax1.plot(epochs, acc,     label="Train Accuracy")
    ax1.plot(epochs, val_acc, label="Val Accuracy")
    ax1.set_title("Accuracy"); ax1.legend()

    ax2.plot(epochs, loss,     label="Train Loss")
    ax2.plot(epochs, val_loss, label="Val Loss")
    ax2.set_title("Loss"); ax2.legend()

    plt.tight_layout()
    plt.savefig("model/training_history.png", dpi=150)
    plt.close()
    print("Training history saved to model/training_history.png")


# ── Entry Point ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--data_dir", type=str, required=True,
        help="Path to PlantVillage tomato folder (contains class subfolders)"
    )
    parser.add_argument(
        "--save_path", type=str, default="model/plant_disease_model.h5",
        help="Where to save the trained model"
    )
    args = parser.parse_args()
    train(args.data_dir, args.save_path)
