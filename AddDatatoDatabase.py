import firebase_admin
from firebase_admin import credentials
from firebase_admin import db

cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred, {
    "databaseURL": "https://your-project-default-rtdb.firebaseio.com/"
})

ref = db.reference("Students")

data = {
    "210420104029": {
        "name": "Abhi Sathwik B",
        "major": "CSE",
        "starting_year": 2020,
        "total_attendance": 7,
        "standing": "G",
        "year": 4,
        "last_attendance_time": "2024-03-19 16:20:05"
    },
    "210420104032": {
        "name": "Sai Teja",
        "major": "CSE",
        "starting_year": 2020,
        "total_attendance": 7,
        "standing": "G",
        "year": 4,
        "last_attendance_time": "2024-03-19 16:22:05"
    },
    "210420104038": {
        "name": "Snehan",
        "major": "CSE",
        "starting_year": 2020,
        "total_attendance": 12,
        "standing": "B",
        "year": 4,
        "last_attendance_time": "2024-03-19 16:26:05"
    },
    "210420104050": {
        "name": "Bharath",
        "major": "CSE",
        "starting_year": 2020,
        "total_attendance": 7,
        "standing": "G",
        "year": 4,
        "last_attendance_time": "2024-03-19 16:23:05"
    }
}

for key, value in data.items():
    ref.child(key).set(value)
