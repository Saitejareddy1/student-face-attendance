# Student Face Attendance System

![Python](https://img.shields.io/badge/python-3.10+-blue?style=flat-square&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.5+-green?style=flat-square&logo=opencv&logoColor=white)
![Firebase](https://img.shields.io/badge/Firebase-Realtime%20DB-orange?style=flat-square&logo=firebase&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-orange?style=flat-square)

A real-time automated **Student Attendance System** using machine learning and facial recognition. Built with **Python**, **OpenCV**, **face_recognition (`dlib`)**, **CVZone**, and **Firebase Realtime Database & Storage**, the system captures live webcam frames, matches student faces against pre-encoded embeddings, prevents duplicate check-ins within a cooldown window, and updates attendance records in the cloud automatically.

## Key Features

- **Real-Time Face Detection & Recognition (`main.py`):** Streams live webcam video, resizes frames for fast inference, and matches faces using `face_recognition` (HOG/dlib encodings).
- **Automated Encoding & Cloud Sync (`EncodeGenerator.py`):** Scans the `Images/` directory, uploads student photos to Firebase Storage, generates facial encodings, and serializes them into `EncodeFile.p`.
- **Firebase Realtime Database Integration (`AddDatatoDatabase.py`):** Seeds student records (`name`, `major`, `starting_year`, `standing`, `year`, `total_attendance`, `last_attendance_time`) under the `Students/` node.
- **Duplicate Check-In Prevention:** Checks elapsed time since `last_attendance_time` (30-second cooldown) and switches the UI to **Already Marked** mode to prevent repeat logs.
- **Live Status Overlay UI:** Uses `cvzone` and mode images (`Resources/Modes`) to display bounding boxes, student profile details, photos, and attendance status directly on the video feed.

## Architecture

```mermaid
flowchart LR
    A[Webcam Feed<br/>OpenCV] --> B[main.py<br/>Detect & Encode]
    C[Images/ Folder] --> D[EncodeGenerator.py]
    D --> E[EncodeFile.p]
    D --> F[(Firebase Storage)]
    E --> B
    G[AddDatatoDatabase.py] --> H[(Firebase Realtime DB)]
    B <--> H
    B <--> F
    B --> I[Live Attendance UI<br/>cvzone]
```

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Language** | Python 3.x |
| **Computer Vision** | OpenCV (`cv2`), `cvzone`, `face_recognition`, `dlib`, NumPy |
| **Cloud Backend** | Firebase Realtime Database & Cloud Storage (`firebase-admin`) |
| **Serialization** | `pickle` (`EncodeFile.p`) |

## Project Structure

```text
student-face-attendance/
├── AddDatatoDatabase.py   # Seeds student metadata into Firebase Realtime DB
├── EncodeGenerator.py     # Generates face encodings & uploads images to Storage
├── main.py                # Real-time webcam recognition & attendance logger
├── requirements.txt       # Python dependencies
├── .gitignore             # Excludes serviceAccountKey.json, EncodeFile.p, Images/
└── LICENSE                # MIT license
```

## Setup & Usage

### Prerequisites
- Python 3.10+ and a working webcam
- A Firebase project with **Realtime Database** and **Storage** enabled
- Your downloaded Firebase **`serviceAccountKey.json`** placed in the project root (ignored by `.gitignore`)

### 1. Clone the repository
```bash
git clone [https://github.com/Saitejareddy1/student-face-attendance.git](https://github.com/Saitejareddy1/student-face-attendance.git)
cd student-face-attendance
```

### 2. Create a virtual environment & install dependencies
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Firebase
Update the placeholder `databaseURL` and `storageBucket` strings in `AddDatatoDatabase.py`, `EncodeGenerator.py`, and `main.py` with your Firebase project values, and place `serviceAccountKey.json` in the root folder.

### 4. Run the pipeline
1. Add student images (`<student_id>.png` or `.jpg`) to an `Images/` folder, and UI assets to `Resources/background.png` and `Resources/Modes/`.
2. Seed the database:
   ```bash
   python AddDatatoDatabase.py
   ```
3. Generate face encodings and upload images:
   ```bash
   python EncodeGenerator.py
   ```
4. Launch real-time attendance tracking (press `Esc` to exit):
   ```bash
   python main.py
   ```

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
