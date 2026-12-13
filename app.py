from flask import Flask, render_template, request, send_from_directory
import os
import sqlite3
import tensorflow as tf
from werkzeug.utils import secure_filename
from PIL import Image

MODEL_PATH="crop_disease_model.keras"
model=tf.keras.models.load_model(MODEL_PATH)
print("Model output shape:",model.output_shape);
print("AI model loaded successfully")

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"]=5*1024*1024

MODEL_PATH=os.path.join(os.path.dirname(__file__), "crop_disease_model.keras")
model=tf.keras.models.load_model(MODEL_PATH)
print("AI model loaded successfully")

UPLOAD_FOLDER = os.path.join(app.root_path, "uploads")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    file = request.files.get("leaf_image")
    if not file or not file.filename:
        return render_template(
        "error.html",
        message="Please select a crop leaf image before analyzing."
    ), 400
    if file and file.filename:
        filename = secure_filename(file.filename)
        if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
            return "Invalid file type. Please upload a JPG, JPEG, or PNG image.", 400
        file_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )
        file.save(file_path)
        try:
            with Image.open(file_path) as uploaded_image:
                uploaded_image.verify()
        except Exception:
            os.remove(file_path)
            return "Invalid or corrupted image. Please upload a valid JPG, JPEG, or PNG image.", 400
        image = tf.keras.utils.load_img(
        file_path,
        target_size=(224, 224)
    )
    image_array = tf.keras.utils.img_to_array(image)
    image_array = tf.expand_dims(image_array, axis=0)
    # Apply MobileNetV2 preprocessing
    image_array = tf.keras.applications.mobilenet_v2.preprocess_input(image_array)
    predictions = model.predict(image_array)
    predicted_class = tf.argmax(predictions[0]).numpy()
    confidence = float(tf.reduce_max(predictions[0]).numpy())
    class_names = [
        "Corn Gray Leaf Spot",
        "Corn Common Rust",
        "Corn Healthy",
        "Potato Early Blight",
        "Potato Late Blight",
        "Potato Healthy",
        "Tomato Early Blight",
        "Tomato Late Blight",
        "Tomato Healthy"
    ]
    disease = class_names[predicted_class]
    if confidence < 0.60:
        confidence_warning = (
            "Low confidence. Please upload a clearer leaf image "
            "and treat this prediction as uncertain."
        )
    else:
        confidence_warning = None
    crop, disease_name = disease.split(" ", 1)

    database_path = os.path.join(
        os.path.dirname(__file__),
        "database",
        "crop_disease.db"
    )

    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT symptoms, causes, prevention, fertilizer_advice
        FROM diseases
        WHERE crop = ? AND disease = ?
    """, (crop, disease_name))

    disease_info = cursor.fetchone()
    connection.close()
    if disease_info:
        symptoms, causes, prevention, fertilizer_advice = disease_info
        return render_template(
            "result.html",
            disease=disease,
            confidence=confidence,
            confidence_warning=confidence_warning,
            symptoms=symptoms,
            causes=causes,
            prevention=prevention,
            fertilizer_advice=fertilizer_advice,
            image_filename=filename
        )

    return f"""
    <h2>Prediction Result</h2>
    <p><b>Disease:</b> {disease}</p>
    <p><b>Confidence:</b> {confidence * 100:.2f}%</p>
    <p>No additional information found in the database.</p>
    """
    return "No image was uploaded."

@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename
    )

@app.errorhandler(413)
def file_too_large(error):
    return render_template(
        "error.html",
        message="Your image is too large. The maximum allowed size is 5 MB."
    ), 413

if __name__ == "__main__":
    
    app.run(debug=True)
