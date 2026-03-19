# import os
# import numpy as np
# import tensorflow as tf
# from tensorflow.keras import layers

# # Folder where your images already are
# UPLOAD_DIR = "uploads"          # relative to backend/
# MODEL_DIR = "models"
# MODEL_PATH = os.path.join(MODEL_DIR, "plant_type_efficientnet.h5")

# CLASS_NAMES = ["potato", "tomato"]
# IMG_SIZE = (224, 224)
# BATCH_SIZE = 16
# EPOCHS = 5  # increase if you want better accuracy


# def collect_files_from_uploads():
#     """
#     Reads backend/uploads and labels images by filename:
#     - potato_*.jpg -> class 0 (potato)
#     - tomato_*.jpg -> class 1 (tomato)
#     """
#     filepaths = []
#     labels = []

#     if not os.path.isdir(UPLOAD_DIR):
#         raise RuntimeError(
#             f"UPLOAD_DIR '{UPLOAD_DIR}' not found. "
#             f"Run the app and make a few predictions first so images are saved."
#         )

#     for fname in os.listdir(UPLOAD_DIR):
#         lower = fname.lower()
#         if not (lower.endswith(".jpg") or lower.endswith(".jpeg") or lower.endswith(".png")):
#             continue

#         if lower.startswith("potato_"):
#             label = 0  # potato
#         elif lower.startswith("tomato_"):
#             label = 1  # tomato
#         else:
#             # skip unknown file names
#             continue

#         filepaths.append(os.path.join(UPLOAD_DIR, fname))
#         labels.append(label)

#     if len(filepaths) < 10:
#         raise RuntimeError(
#             f"Not enough labeled images in '{UPLOAD_DIR}'. "
#             f"Have {len(filepaths)}, need at least ~10–20. "
#             f"Make more predictions so more potato_*.jpg and tomato_*.jpg are stored."
#         )

#     print(f"Found {len(filepaths)} images in '{UPLOAD_DIR}' "
#           f"({labels.count(0)} potato, {labels.count(1)} tomato).")
#     return np.array(filepaths), np.array(labels, dtype=np.int32)


# def load_and_preprocess(path, label):
#     """Read JPEG, resize to IMG_SIZE, normalize to [0,1]."""
#     img_bytes = tf.io.read_file(path)

#     # IMPORTANT CHANGE: use decode_jpeg so the tensor has a valid shape.
#     # Your files are all .jpg from the app.
#     img = tf.io.decode_jpeg(img_bytes, channels=3)  # shape: [H, W, 3]

#     # Resize + normalize
#     img = tf.image.resize(img, IMG_SIZE)
#     img = tf.cast(img, tf.float32) / 255.0

#     return img, label


# def build_efficientnet_model(num_classes=2, input_shape=(224, 224, 3)):
#     base_model = tf.keras.applications.EfficientNetB0(
#         include_top=False,
#         weights="imagenet",
#         input_shape=input_shape,
#     )
#     base_model.trainable = False  # feature extractor

#     inputs = tf.keras.Input(shape=input_shape)
#     x = tf.keras.applications.efficientnet.preprocess_input(inputs)
#     x = base_model(x, training=False)
#     x = layers.GlobalAveragePooling2D()(x)
#     x = layers.Dropout(0.2)(x)
#     outputs = layers.Dense(num_classes, activation="softmax")(x)

#     model = tf.keras.Model(inputs, outputs)
#     model.compile(
#         optimizer=tf.keras.optimizers.Adam(1e-3),
#         loss="sparse_categorical_crossentropy",
#         metrics=["accuracy"],
#     )
#     return model


# def main():
#     filepaths, labels = collect_files_from_uploads()

#     # Shuffle and split into train/val
#     indices = np.arange(len(filepaths))
#     np.random.shuffle(indices)
#     filepaths = filepaths[indices]
#     labels = labels[indices]

#     split = int(0.8 * len(filepaths))
#     train_paths, val_paths = filepaths[:split], filepaths[split:]
#     train_labels, val_labels = labels[:split], labels[split:]

#     print(f"Training on {len(train_paths)}, validating on {len(val_paths)}")

#     train_ds = tf.data.Dataset.from_tensor_slices((train_paths, train_labels))
#     train_ds = train_ds.map(load_and_preprocess, num_parallel_calls=tf.data.AUTOTUNE)
#     train_ds = train_ds.shuffle(100).batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)

#     val_ds = tf.data.Dataset.from_tensor_slices((val_paths, val_labels))
#     val_ds = val_ds.map(load_and_preprocess, num_parallel_calls=tf.data.AUTOTUNE)
#     val_ds = val_ds.batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)

#     model = build_efficientnet_model(num_classes=len(CLASS_NAMES))
#     model.summary()

#     print("Starting training...")
#     model.fit(train_ds, validation_data=val_ds, epochs=EPOCHS)

#     os.makedirs(MODEL_DIR, exist_ok=True)
#     model.save(MODEL_PATH)
#     print(f"✅ Plant type model saved to: {MODEL_PATH}")


# if __name__ == "__main__":
#     main()
import os
import argparse
import datetime
import numpy as np

# Delay TensorFlow import so `--help` and simple checks work when TF isn't installed.
try:
    import tensorflow as tf
    from tensorflow.keras import layers
    TF_AVAILABLE = True
except Exception:
    tf = None
    layers = None
    TF_AVAILABLE = False

# Folder where your images already are
UPLOAD_DIR = "uploads"          # relative to backend/
MODEL_DIR = "models"

CLASS_NAMES = ["potato", "tomato"]
IMG_SIZE = (224, 224)
DEFAULT_BATCH_SIZE = 16
DEFAULT_EPOCHS = 10  # feel free to increase for better accuracy


def collect_files_from_uploads():
    """
    Reads backend/uploads and labels images by filename:
    - potato_*.jpg/.jpeg/.png -> class 0 (potato)
    - tomato_*.jpg/.jpeg/.png -> class 1 (tomato)
    """
    filepaths = []
    labels = []

    if not os.path.isdir(UPLOAD_DIR):
        raise RuntimeError(
            f"UPLOAD_DIR '{UPLOAD_DIR}' not found. "
            f"Run the app and make a few predictions first so images are saved."
        )

    for fname in os.listdir(UPLOAD_DIR):
        lower = fname.lower()
        if not (lower.endswith(".jpg") or lower.endswith(".jpeg") or lower.endswith(".png")):
            continue

        if lower.startswith("potato_"):
            label = 0  # potato
        elif lower.startswith("tomato_"):
            label = 1  # tomato
        else:
            # skip unknown file names
            continue

        filepaths.append(os.path.join(UPLOAD_DIR, fname))
        labels.append(label)

    if len(filepaths) < 10:
        raise RuntimeError(
            f"Not enough labeled images in '{UPLOAD_DIR}'. "
            f"Have {len(filepaths)}, need at least ~10–20. "
            f"Make more predictions so more potato_*.jpg and tomato_*.jpg are stored."
        )

    print(
        f"Found {len(filepaths)} images in '{UPLOAD_DIR}' "
        f"({labels.count(0)} potato, {labels.count(1)} tomato)."
    )
    return np.array(filepaths), np.array(labels, dtype=np.int32)


def load_and_preprocess(path, label):
    """Read image, decode, resize to IMG_SIZE, return float32 tensor.

    Returns image in float32 [0,255] range to allow Keras preprocessing
    layers (like EfficientNet preprocess_input) to work correctly.
    """
    img_bytes = tf.io.read_file(path)
    img = tf.io.decode_image(img_bytes, channels=3, expand_animations=False)
    img.set_shape([None, None, 3])
    img = tf.image.resize(img, IMG_SIZE)
    img = tf.cast(img, tf.float32)
    return img, label


def make_augmentation():
    """Return a Keras augmentation Sequential to apply during training."""
    return tf.keras.Sequential([
        layers.RandomFlip("horizontal"),
        layers.RandomRotation(0.1),
        layers.RandomZoom(0.1),
        layers.RandomContrast(0.1),
    ], name="augmentation")


def evaluate_and_save(model, val_ds, val_paths, val_labels, model_name, stage="final", out_dir="models"):
    """Evaluate model on validation dataset and save classification report + confusion matrix."""
    # Import plotting and metrics here so the top-level script can run without these optional deps
    try:
        import matplotlib.pyplot as plt
        import seaborn as sns
        from sklearn.metrics import classification_report, confusion_matrix
    except Exception as e:
        raise RuntimeError("Evaluation requires 'matplotlib', 'seaborn' and 'scikit-learn'.\nInstall them with: python -m pip install -r requirements.txt") from e

    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    os.makedirs(out_dir, exist_ok=True)
    report_txt = os.path.join(out_dir, f"report_{model_name}_{stage}_{timestamp}.txt")
    cm_png = os.path.join(out_dir, f"confusion_{model_name}_{stage}_{timestamp}.png")

    # Predict
    preds = model.predict(val_ds)
    pred_labels = np.argmax(preds, axis=1)

    # If val_ds batches are used, ensure we compare with provided val_labels
    try:
        true_labels = np.array(val_labels)
    except Exception:
        true_labels = np.array([])

    report = classification_report(true_labels, pred_labels, target_names=CLASS_NAMES)
    with open(report_txt, "w") as f:
        f.write(report)
    print(f"Saved classification report to: {report_txt}")

    cm = confusion_matrix(true_labels, pred_labels)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', xticklabels=CLASS_NAMES, yticklabels=CLASS_NAMES)
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.title(f'Confusion Matrix: {model_name} ({stage})')
    plt.savefig(cm_png)
    plt.close()
    print(f"Saved confusion matrix to: {cm_png}")

    # Generate Grad-CAM overlays for a small set of misclassified examples
    try:
        from gradcam import make_gradcam_heatmap, save_and_overlay_heatmap
        import cv2
        overlays_dir = os.path.join(out_dir, f"overlays_{model_name}_{stage}_{timestamp}")
        os.makedirs(overlays_dir, exist_ok=True)

        mis_idx = np.where(true_labels != pred_labels)[0]
        max_examples = min(20, len(mis_idx))
        for i in range(max_examples):
            idx = mis_idx[i]
            img_path = val_paths[idx]
            try:
                # Load image, resize to model input
                img = cv2.imread(img_path)
                if img is None:
                    continue
                img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                img_resized = cv2.resize(img_rgb, IMG_SIZE)
                img_array = np.expand_dims(img_resized.astype('float32'), axis=0)

                heatmap = make_gradcam_heatmap(img_array, model)
                out_path = os.path.join(overlays_dir, f"mis_{i}_true{true_labels[idx]}_pred{pred_labels[idx]}.png")
                save_and_overlay_heatmap(img_path, heatmap, out_path)
            except Exception as e:
                print(f"Warning: failed to create Grad-CAM for {img_path}: {e}")
        print(f"Saved Grad-CAM overlays to: {overlays_dir}")
    except Exception as e:
        print(f"Grad-CAM generation skipped: {e}")


def build_efficientnet_model(num_classes=2, input_shape=(224, 224, 3), augmentation=None, fine_tune_layers=0):
    base_model = tf.keras.applications.EfficientNetB0(
        include_top=False,
        weights="imagenet",
        input_shape=input_shape,
    )
    base_model.trainable = False

    inputs = tf.keras.Input(shape=input_shape)
    x = inputs
    if augmentation is not None:
        x = augmentation(x)

    # EfficientNet preprocess
    x = tf.keras.applications.efficientnet.preprocess_input(x)
    x = base_model(x, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.3)(x)
    outputs = layers.Dense(num_classes, activation="softmax")(x)

    model = tf.keras.Model(inputs, outputs)

    # Optionally fine-tune last N layers
    if fine_tune_layers and fine_tune_layers > 0:
        # Unfreeze the last `fine_tune_layers` layers of the base model
        for layer in base_model.layers[-fine_tune_layers:]:
            layer.trainable = True

    model.compile(
        optimizer=tf.keras.optimizers.Adam(1e-4),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    return model


def build_small_cnn(num_classes=2, input_shape=(224, 224, 3), augmentation=None):
    inputs = tf.keras.Input(shape=input_shape)
    x = inputs
    if augmentation is not None:
        x = augmentation(x)

    # normalize to [0,1] for small CNN
    x = layers.Rescaling(1.0 / 255)(x)
    x = layers.Conv2D(32, 3, activation="relu")(x)
    x = layers.MaxPool2D()(x)
    x = layers.Conv2D(64, 3, activation="relu")(x)
    x = layers.MaxPool2D()(x)
    x = layers.Conv2D(128, 3, activation="relu")(x)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.3)(x)
    outputs = layers.Dense(num_classes, activation="softmax")(x)

    model = tf.keras.Model(inputs, outputs)
    model.compile(
        optimizer=tf.keras.optimizers.Adam(1e-3),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    return model


def main():
    parser = argparse.ArgumentParser(description="Train plant type model")
    parser.add_argument("--model", choices=["efficientnet", "cnn"], default="efficientnet")
    parser.add_argument("--epochs", type=int, default=DEFAULT_EPOCHS)
    parser.add_argument("--batch_size", type=int, default=DEFAULT_BATCH_SIZE)
    parser.add_argument("--fine_tune_layers", type=int, default=0,
                        help="Number of EfficientNet layers to unfreeze for fine-tuning")
    parser.add_argument("--two_stage", action="store_true", help="Run two-stage training: frozen base then fine-tune")
    parser.add_argument("--initial_epochs", type=int, default=5, help="Initial frozen training epochs for two-stage flow")
    parser.add_argument("--fine_tune_epochs", type=int, default=5, help="Fine-tuning epochs for two-stage flow")
    args = parser.parse_args()

    if not TF_AVAILABLE:
        print("TensorFlow is not available in this environment. Install TensorFlow to run training:")
        print("  python -m pip install -r requirements.txt")
        return

    filepaths, labels = collect_files_from_uploads()

    # Shuffle and split into train/val
    indices = np.arange(len(filepaths))
    np.random.shuffle(indices)
    filepaths = filepaths[indices]
    labels = labels[indices]

    split = int(0.8 * len(filepaths))
    train_paths, val_paths = filepaths[:split], filepaths[split:]
    train_labels, val_labels = labels[:split], labels[split:]

    print(f"Training on {len(train_paths)}, validating on {len(val_paths)}")

    batch_size = args.batch_size
    epochs = args.epochs

    train_ds = tf.data.Dataset.from_tensor_slices((train_paths, train_labels))
    train_ds = (
        train_ds
        .map(load_and_preprocess, num_parallel_calls=tf.data.AUTOTUNE)
        .shuffle(200)
        .batch(batch_size)
        .prefetch(tf.data.AUTOTUNE)
    )

    val_ds = tf.data.Dataset.from_tensor_slices((val_paths, val_labels))
    val_ds = (
        val_ds
        .map(load_and_preprocess, num_parallel_calls=tf.data.AUTOTUNE)
        .batch(batch_size)
        .prefetch(tf.data.AUTOTUNE)
    )

    augmentation = make_augmentation()

    # compute simple class weights to help with imbalance
    counts = [int((labels == i).sum()) for i in range(len(CLASS_NAMES))]
    total = sum(counts)
    class_weight = {i: total / (len(CLASS_NAMES) * max(1, counts[i])) for i in range(len(CLASS_NAMES))}

    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    os.makedirs(MODEL_DIR, exist_ok=True)

    if args.model == "efficientnet":
        model_name = "efficientnet_b0"
        if args.two_stage:
            # Stage 1: frozen base
            print("Two-stage training: Stage 1 (frozen base)")
            model = build_efficientnet_model(num_classes=len(CLASS_NAMES), input_shape=(*IMG_SIZE, 3), augmentation=augmentation, fine_tune_layers=0)
            model.summary()
            temp_path = os.path.join(MODEL_DIR, f"temp_{model_name}_{timestamp}.h5")
            callbacks_stage1 = [
                tf.keras.callbacks.ModelCheckpoint(filepath=temp_path, save_best_only=True, monitor="val_accuracy", mode="max"),
                tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=5, restore_best_weights=True)
            ]
            model.fit(train_ds, validation_data=val_ds, epochs=args.initial_epochs, callbacks=callbacks_stage1, class_weight=class_weight)

            # Evaluate after stage 1
            try:
                evaluate_and_save(model, val_ds, val_paths, val_labels, model_name, stage="stage1", out_dir=MODEL_DIR)
            except Exception as e:
                print(f"Warning: evaluation after stage1 failed: {e}")

            # Stage 2: fine-tune last N layers
            print(f"Two-stage training: Stage 2 (unfreeze last {args.fine_tune_layers} layers)")
            ft_model = build_efficientnet_model(num_classes=len(CLASS_NAMES), input_shape=(*IMG_SIZE, 3), augmentation=augmentation, fine_tune_layers=args.fine_tune_layers)
            ft_model.load_weights(temp_path)
            ft_path = os.path.join(MODEL_DIR, f"plant_type_{model_name}_{timestamp}_ft.h5")
            callbacks_stage2 = [
                tf.keras.callbacks.ModelCheckpoint(filepath=ft_path, save_best_only=True, monitor="val_accuracy", mode="max"),
                tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=5, restore_best_weights=True),
                tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=3)
            ]
            ft_model.fit(train_ds, validation_data=val_ds, epochs=args.fine_tune_epochs, callbacks=callbacks_stage2, class_weight=class_weight)
            print(f"✅ Plant type model saved to: {ft_path}")

            # Evaluate after fine-tuning
            try:
                evaluate_and_save(ft_model, val_ds, val_paths, val_labels, model_name, stage="finetune", out_dir=MODEL_DIR)
            except Exception as e:
                print(f"Warning: evaluation after fine-tune failed: {e}")
        else:
            model = build_efficientnet_model(num_classes=len(CLASS_NAMES), input_shape=(*IMG_SIZE, 3), augmentation=augmentation, fine_tune_layers=args.fine_tune_layers)
            model.summary()
            model_path = os.path.join(MODEL_DIR, f"plant_type_{model_name}_{timestamp}.h5")
            callbacks = [
                tf.keras.callbacks.ModelCheckpoint(filepath=model_path, save_best_only=True, monitor="val_accuracy", mode="max"),
                tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=5, restore_best_weights=True),
                tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=3)
            ]
            print("Starting training...")
            model.fit(train_ds, validation_data=val_ds, epochs=epochs, callbacks=callbacks, class_weight=class_weight)
            print(f"✅ Plant type model saved to: {model_path}")
            try:
                evaluate_and_save(model, val_ds, val_paths, val_labels, model_name, stage="final", out_dir=MODEL_DIR)
            except Exception as e:
                print(f"Warning: evaluation after training failed: {e}")
    else:
        model_name = "small_cnn"
        model = build_small_cnn(num_classes=len(CLASS_NAMES), input_shape=(*IMG_SIZE, 3), augmentation=augmentation)
        model.summary()
        model_path = os.path.join(MODEL_DIR, f"plant_type_{model_name}_{timestamp}.h5")
        callbacks = [
            tf.keras.callbacks.ModelCheckpoint(filepath=model_path, save_best_only=True, monitor="val_accuracy", mode="max"),
            tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=5, restore_best_weights=True),
            tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=3)
        ]
        print("Starting training...")
        model.fit(train_ds, validation_data=val_ds, epochs=epochs, callbacks=callbacks, class_weight=class_weight)
        print(f"✅ Plant type model saved to: {model_path}")
        try:
            evaluate_and_save(model, val_ds, val_paths, val_labels, model_name, stage="final", out_dir=MODEL_DIR)
        except Exception as e:
            print(f"Warning: evaluation after training failed: {e}")


if __name__ == "__main__":
    main()
