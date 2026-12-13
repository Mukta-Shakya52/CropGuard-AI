import tensorflow as tf

# Dataset paths
train_dir = r"D:\Crop-Disease-Detection\dataset\train"
test_dir = r"D:\Crop-Disease-Detection\dataset\test"

# Image settings
IMG_SIZE = (224, 224)
BATCH_SIZE = 32

# Preprocess images for MobileNetV2
preprocess_input = tf.keras.applications.mobilenet_v2.preprocess_input

# Load training dataset
train_dataset = tf.keras.utils.image_dataset_from_directory(
    train_dir,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    validation_split=0.2,
    subset="training",
    seed=123
)

# Load validation dataset
val_dataset = tf.keras.utils.image_dataset_from_directory(
    train_dir,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    validation_split=0.2,
    subset="validation",
    seed=123
)

# Load testing dataset
test_dataset = tf.keras.utils.image_dataset_from_directory(
    test_dir,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False
)

# Load testing dataset
test_dataset = tf.keras.utils.image_dataset_from_directory(
    test_dir,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False
)

# Save class names before preprocessing
class_names = train_dataset.class_names

# Apply MobileNetV2 preprocessing
train_dataset = train_dataset.map(
    lambda images, labels: (preprocess_input(images), labels)
)

val_dataset = val_dataset.map(
    lambda images, labels: (preprocess_input(images), labels)
)

test_dataset = test_dataset.map(
    lambda images, labels: (preprocess_input(images), labels)
)

# Display the detected classes
print("Classes:")
print(class_names)

print("Number of classes:", len(class_names))

# Create MobileNetV2 base model
base_model = tf.keras.applications.MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights="imagenet"
)

# Freeze the base model
base_model.trainable = False

# Build our classification model
model = tf.keras.Sequential([
    base_model,
    tf.keras.layers.GlobalAveragePooling2D(),
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dropout(0.3),
    tf.keras.layers.Dense(
        len(class_names),
        activation="softmax"
    )
])

# Display model structure
model.summary()

# Compile the model
model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),    #Adam -> the method used to update the model while learning
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

print("Model compiled successfully!")

# Class weights to handle imbalanced dataset
class_weights = {
    0: 2.08,
    1: 0.87,
    2: 0.93,
    3: 1.01,
    4: 1.07,
    5: 7.05,
    6: 1.08,
    7: 0.55,
    8: 0.67
}

# Train the model
history = model.fit(
    train_dataset,
    validation_data=val_dataset,
    epochs=5
)
print("Training test completed!")
# Evaluate model on test dataset
test_loss, test_accuracy = model.evaluate(test_dataset)
from sklearn.metrics import classification_report, confusion_matrix
import numpy as np

# Get actual labels
y_true = np.concatenate([y.numpy() for x, y in test_dataset])

# Get model predictions
predictions = model.predict(test_dataset)
y_pred = np.argmax(predictions, axis=1)

# Generate classification report
print("\nClassification Report:")
print(classification_report(
    y_true,
    y_pred,
    target_names=class_names
))
print("\nConfusion Matrix:")
print(confusion_matrix(y_true,y_pred))
print("Test Loss:", test_loss)
print("Test Accuracy:", test_accuracy * 100, "%")

model.save("crop_disease_model.keras")
print("Model saved succesfully!")