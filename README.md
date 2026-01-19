🖱️ Virtual AI Mouse

A Virtual AI Mouse system that allows users to control the mouse cursor using hand gestures captured through a webcam. This project uses Computer Vision and Artificial Intelligence to replace traditional hardware mouse interactions.

📌 Features

🖐️ Hand gesture–based mouse control

🖱️ Cursor movement using finger tracking

👆 Left & right click using gesture combinations

🔍 Real-time tracking with webcam

🤖 No external hardware required

🛠️ Technologies Used

Python

OpenCV

MediaPipe

NumPy

PyAutoGUI

🧠 How It Works

Webcam captures real-time video

Hand landmarks are detected using MediaPipe

Finger positions are mapped to screen coordinates

Gestures are interpreted as mouse actions:

Move cursor

Click

Drag

📂 Project Structure
virtual-ai-mouse/
│
├── main.py                # Main application file
├── hand_tracking.py       # Hand landmark detection logic
├── mouse_controller.py   # Cursor movement and click control
├── requirements.txt      # Required dependencies
└── README.md              # Project documentation

▶️ How to Run the Project
1️⃣ Clone the repository
git clone https://github.com/USERNAME/REPO_NAME.git
cd virtual-ai-mouse

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run the application
python main.py

🎯 Use Cases

Touchless computer interaction

Assistive technology for differently-abled users

Human–Computer Interaction research

AI & Computer Vision learning projects

🚀 Future Enhancements

Scroll gesture support

Multi-monitor support

Custom gesture mapping

Voice + gesture hybrid control
