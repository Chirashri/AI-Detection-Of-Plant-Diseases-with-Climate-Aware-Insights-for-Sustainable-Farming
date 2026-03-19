import os
import argparse
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import tensorflow as tf
from sklearn.metrics import classification_report, confusion_matrix

import train_plant_type_model as trainer


def collect_files(upload_dir):
    filepaths = []
    labels = []
    for fname in os.listdir(upload_dir):
        lower = fname.lower()
        if not (lower.endswith('.jpg') or lower.endswith('.jpeg') or lower.endswith('.png')):
            continue
        if lower.startswith('potato_'):
            label = 0
        elif lower.startswith('tomato_'):
            label = 1
        else:
            continue
        filepaths.append(os.path.join(upload_dir, fname))
        labels.append(label)
    return np.array(filepaths), np.array(labels, dtype=np.int32)


def build_dataset(paths, labels, batch_size=16):
    ds = tf.data.Dataset.from_tensor_slices((paths, labels))
    ds = ds.map(trainer.load_and_preprocess, num_parallel_calls=tf.data.AUTOTUNE)
    ds = ds.batch(batch_size).prefetch(tf.data.AUTOTUNE)
    return ds


def evaluate(model_path, upload_dir, batch_size=16, out_dir="."):
    model = tf.keras.models.load_model(model_path)
    paths, labels = collect_files(upload_dir)
    if len(paths) == 0:
        raise RuntimeError(f"No labeled images found in {upload_dir}")

    ds = build_dataset(paths, labels, batch_size=batch_size)
    preds = model.predict(ds)
    pred_labels = np.argmax(preds, axis=1)

    print(classification_report(labels, pred_labels, target_names=trainer.CLASS_NAMES))

    cm = confusion_matrix(labels, pred_labels)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', xticklabels=trainer.CLASS_NAMES, yticklabels=trainer.CLASS_NAMES)
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.title('Confusion Matrix')
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'confusion_matrix.png')
    plt.savefig(out_path)
    print(f"Saved confusion matrix to: {out_path}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--model_path', required=True)
    parser.add_argument('--uploads', default='uploads')
    parser.add_argument('--batch_size', type=int, default=16)
    parser.add_argument('--out_dir', default='.')
    args = parser.parse_args()

    evaluate(args.model_path, args.uploads, batch_size=args.batch_size, out_dir=args.out_dir)
