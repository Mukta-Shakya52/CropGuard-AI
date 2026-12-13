import sqlite3
import os

# Create the database folder if it does not exist
database_folder = "database"
os.makedirs(database_folder, exist_ok=True)

# Database file path
database_path = os.path.join(database_folder, "crop_disease.db")

# Connect to SQLite database
connection = sqlite3.connect(database_path)

# Create cursor
cursor = connection.cursor()

# Create diseases table
cursor.execute("""
CREATE TABLE IF NOT EXISTS diseases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    crop TEXT NOT NULL,
    disease TEXT NOT NULL,
    symptoms TEXT,
    causes TEXT,
    prevention TEXT,
    fertilizer_advice TEXT,
    UNIQUE(crop, disease)
)
""")

# Add our first disease
cursor.execute("""
INSERT OR IGNORE INTO diseases
(crop, disease, symptoms, causes, prevention, fertilizer_advice)
VALUES (?, ?, ?, ?, ?, ?)
""", (
    "Tomato",
    "Early Blight",
    "Brown circular spots with concentric rings on older leaves. Leaves may turn yellow and fall.",
    "Caused by the fungus Alternaria solani.",
    "Remove infected leaves, avoid watering the leaves, maintain good spacing and air circulation.",
    "Maintain balanced plant nutrition, especially adequate nitrogen and potassium. Avoid excessive nitrogen."
))

# Add Tomato Late Blight
cursor.execute("""
INSERT OR IGNORE INTO diseases
(crop, disease, symptoms, causes, prevention, fertilizer_advice)
VALUES (?, ?, ?, ?, ?, ?)
""", (
    "Tomato",
    "Late Blight",
    "Dark, water-soaked spots appear on leaves and may spread rapidly. White fungal growth may appear under humid conditions.",
    "Caused by the oomycete Phytophthora infestans.",
    "Remove infected plant material, avoid overhead watering, provide good air circulation, and avoid prolonged leaf wetness.",
    "Maintain balanced nutrition, including adequate potassium. Avoid excessive nitrogen because overly lush growth can increase disease risk."
))

# Add Tomato Healthy
cursor.execute("""
INSERT OR IGNORE INTO diseases
(crop, disease, symptoms, causes, prevention, fertilizer_advice)
VALUES (?, ?, ?, ?, ?, ?)
""", (
    "Tomato",
    "Healthy",
    "Leaves are generally green and free from characteristic disease lesions or spots.",
    "No specific disease is present.",
    "Maintain proper watering, sunlight, spacing, sanitation, and regular monitoring.",
    "Use balanced nutrition based on soil needs. Avoid excessive fertilizer application."
))

# Add Potato Healthy
cursor.execute("""
INSERT OR IGNORE INTO diseases
(crop, disease, symptoms, causes, prevention, fertilizer_advice)
VALUES (?, ?, ?, ?, ?, ?)
""", (
    "Potato",
    "Healthy",
    "Leaves are green and generally free from characteristic disease spots, lesions, or discoloration.",
    "No specific disease is present.",
    "Maintain proper irrigation, good soil drainage, adequate spacing, and regular monitoring.",
    "Use balanced nutrition according to soil requirements. Avoid excessive fertilizer application."
))

# Add Potato Early Blight
cursor.execute("""
INSERT OR IGNORE INTO diseases
(crop, disease, symptoms, causes, prevention, fertilizer_advice)
VALUES (?, ?, ?, ?, ?, ?)
""", (
    "Potato",
    "Early Blight",
    "Dark brown circular spots with concentric rings appear on older leaves. Affected leaves may turn yellow and fall.",
    "Caused by the fungus Alternaria solani.",
    "Remove infected leaves, maintain good air circulation, avoid prolonged leaf wetness, and practice good field sanitation.",
    "Maintain balanced nutrition, particularly adequate nitrogen and potassium, based on soil requirements."
))

# Add Potato Late Blight
cursor.execute("""
INSERT OR IGNORE INTO diseases
(crop, disease, symptoms, causes, prevention, fertilizer_advice)
VALUES (?, ?, ?, ?, ?, ?)
""", (
    "Potato",
    "Late Blight",
    "Dark, water-soaked lesions appear on leaves and may spread quickly. White growth can develop under humid conditions.",
    "Caused by the oomycete Phytophthora infestans.",
    "Remove infected plant material, avoid overhead irrigation, improve air circulation, and maintain good field sanitation.",
    "Maintain balanced nutrition with adequate potassium and other nutrients according to soil requirements. Avoid excessive nitrogen."
))

# Add Corn Healthy
cursor.execute("""
INSERT OR IGNORE INTO diseases
(crop, disease, symptoms, causes, prevention, fertilizer_advice)
VALUES (?, ?, ?, ?, ?, ?)
""", (
    "Corn",
    "Healthy",
    "Leaves are green and generally free from characteristic disease lesions, rust pustules, or gray spots.",
    "No specific disease is present.",
    "Maintain proper irrigation, sunlight, spacing, soil fertility, and regular crop monitoring.",
    "Use balanced nutrients according to soil requirements. Avoid excessive fertilizer application."
))

# Add Corn Common Rust
cursor.execute("""
INSERT OR IGNORE INTO diseases
(crop, disease, symptoms, causes, prevention, fertilizer_advice)
VALUES (?, ?, ?, ?, ?, ?)
""", (
    "Corn",
    "Common Rust",
    "Small reddish-brown to orange rust-colored pustules appear on both sides of the leaves.",
    "Caused by the fungus Puccinia sorghi.",
    "Use resistant varieties when available, maintain good crop management, and remove heavily infected plant material.",
    "Maintain balanced plant nutrition, especially adequate potassium and other nutrients according to soil requirements."
))

# Add Corn Gray Leaf Spot
cursor.execute("""
INSERT OR IGNORE INTO diseases
(crop, disease, symptoms, causes, prevention, fertilizer_advice)
VALUES (?, ?, ?, ?, ?, ?)
""", (
    "Corn",
    "Gray Leaf Spot",
    "Long, narrow gray to tan lesions develop on the leaves, often between the leaf veins.",
    "Caused by the fungus Cercospora zeae-maydis.",
    "Use resistant varieties when available, maintain good field sanitation, and avoid prolonged leaf wetness.",
    "Maintain balanced nutrition according to soil requirements, including adequate potassium and other essential nutrients."
))

# Save changes
connection.commit()

print("Database created successfully!")
print("Tomato Early Blight added successfully!")

# Close database
connection.close()