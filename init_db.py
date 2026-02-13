import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS users")
cursor.execute("DROP TABLE IF EXISTS assets")
cursor.execute("DROP TABLE IF EXISTS facilities")

cursor.execute("""
CREATE TABLE facilities (
    facility_id INTEGER PRIMARY KEY AUTOINCREMENT,
    facility_name TEXT UNIQUE NOT NULL
)
""")

cursor.execute("""
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('admin', 'viewer'))
)
""")

cursor.execute("""
CREATE TABLE assets (
    asset_id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_name TEXT NOT NULL,
    category TEXT NOT NULL,
    facility_id INTEGER NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (facility_id) REFERENCES facilities(facility_id)
)
""")

# Insert facilities
facilities = ["Winder St", "Kenrol", "Hawaii East", "Hawaii West", "Hawaii Central"]
for facility in facilities:
    cursor.execute(
        "INSERT INTO facilities (facility_name) VALUES (?)",
        (facility,)
    )

# Insert users
cursor.execute("""
INSERT INTO users (username, password_hash, role)
VALUES (?, ?, ?)
""", ("admin", generate_password_hash("admin123"), "admin"))

cursor.execute("""
INSERT INTO users (username, password_hash, role)
VALUES (?, ?, ?)
""", ("viewer", generate_password_hash("viewer123"), "viewer"))

# Insert 50+ seed assets distributed across facilities
assets_data = [
    # Winder St (10 items)
    ("Desk Chair", "Furniture", 1, "active"),
    ("Conference Table", "Furniture", 1, "active"),
    ("Bookshelf", "Furniture", 1, "active"),
    ("Desk Lamp", "Appliances", 1, "active"),
    ("Refrigerator", "Appliances", 1, "active"),
    ("Microwave", "Appliances", 1, "maintenance"),
    ("Filing Cabinet", "Furniture", 1, "active"),
    ("Whiteboard", "Furniture", 1, "active"),
    ("Coffee Maker", "Appliances", 1, "active"),
    ("Monitor Stand", "Furniture", 1, "inactive"),
    
    # Kenrol (11 items)
    ("Office Chair", "Furniture", 2, "active"),
    ("Standing Desk", "Furniture", 2, "active"),
    ("Sofa", "Furniture", 2, "active"),
    ("Water Cooler", "Appliances", 2, "active"),
    ("Printer", "Appliances", 2, "maintenance"),
    ("Scanner", "Appliances", 2, "active"),
    ("Desk", "Furniture", 2, "active"),
    ("Trash Can", "Furniture", 2, "active"),
    ("Document Shredder", "Appliances", 2, "active"),
    ("Wall Clock", "Furniture", 2, "active"),
    ("Storage Cabinet", "Furniture", 2, "active"),
    
    # Hawaii East (11 items)
    ("Ergonomic Chair", "Furniture", 3, "active"),
    ("Work Table", "Furniture", 3, "active"),
    ("Cabinet", "Furniture", 3, "active"),
    ("Air Purifier", "Appliances", 3, "active"),
    ("Humidifier", "Appliances", 3, "active"),
    ("Floor Lamp", "Furniture", 3, "active"),
    ("Desk Organizer", "Furniture", 3, "active"),
    ("Paper Shredder", "Appliances", 3, "inactive"),
    ("Fan", "Appliances", 3, "active"),
    ("Monitor", "Appliances", 3, "active"),
    ("Keyboard and Mouse Set", "Appliances", 3, "active"),
    
    # Hawaii West (11 items)
    ("Task Chair", "Furniture", 4, "active"),
    ("Meeting Table", "Furniture", 4, "active"),
    ("Lounge Chair", "Furniture", 4, "active"),
    ("Refrigerator", "Appliances", 4, "active"),
    ("Freezer", "Appliances", 4, "maintenance"),
    ("Dishwasher", "Appliances", 4, "active"),
    ("Coat Rack", "Furniture", 4, "active"),
    ("Rug", "Furniture", 4, "active"),
    ("Kettle", "Appliances", 4, "active"),
    ("Toaster", "Appliances", 4, "active"),
    ("Magazine Holder", "Furniture", 4, "active"),
    
    # Hawaii Central (12 items)
    ("Leather Chair", "Furniture", 5, "active"),
    ("Executive Desk", "Furniture", 5, "active"),
    ("Credenza", "Furniture", 5, "active"),
    ("Copier", "Appliances", 5, "active"),
    ("Fax Machine", "Appliances", 5, "maintenance"),
    ("Telephone System", "Appliances", 5, "active"),
    ("Bookcase", "Furniture", 5, "active"),
    ("Blinds", "Furniture", 5, "active"),
    ("Space Heater", "Appliances", 5, "active"),
    ("Desk Pad", "Furniture", 5, "active"),
    ("Webcam", "Appliances", 5, "active"),
    ("Desk Organizer Drawer", "Furniture", 5, "active"),
]

for asset_name, category, facility_id, status in assets_data:
    cursor.execute(
        "INSERT INTO assets (asset_name, category, facility_id, status) VALUES (?, ?, ?, ?)",
        (asset_name, category, facility_id, status)
    )

conn.commit()
conn.close()

print("Database initialized successfully with 5 facilities and 55 assets.")
