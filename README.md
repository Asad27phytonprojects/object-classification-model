🧠 Object Detection Using YOLOv8

This project detects and tracks real-world objects in videos using YOLOv8 (You Only Look Once) — a state-of-the-art deep learning model for real-time object detection.
It can recognize multiple common objects such as people, cars, bottles, phones, and more.

🚀 Features

🎥 Detects objects in videos or live webcam feed

⚡ Runs on GPU (if available) for faster performance

🧩 Uses Ultralytics YOLOv8 for accurate detections

🧱 Easily customizable for custom datasets

💾 Lightweight and beginner-friendly project structure

🧰 Requirements

Before running the project, install the following:

pip install ultralytics opencv-python torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu116


⚠️ Note: The --index-url part installs PyTorch with CUDA 11.6, suitable for older GPUs like the NVIDIA GT 730.
If you don’t have a GPU, you can skip it.

🧩 How It Works

The model loads YOLOv8 (pretrained on the COCO dataset).

It reads frames from a video (or webcam).

YOLO detects objects in each frame and draws bounding boxes.

The processed frames are displayed in real time.

🖥️ Run the Project

Save your video (e.g., sample_video.mp4) in the same folder as your script and run:

python detect_video.py


Or, for real-time webcam detection, change:

cap = cv2.VideoCapture('sample_video.mp4')


to:

cap = cv2.VideoCapture(0)

⚙️ GPU Setup (Optional)

If you have an NVIDIA GPU:

import torch
print(torch.cuda.is_available())


If it prints True, your GPU is active.
In your code, force YOLO to use it:

model.to('cuda')

🧠 Example Output

YOLO will detect and label objects such as:

person, car, chair, dog, cup, phone, bottle


Each detection includes a confidence score and bounding box.

🛠️ Project Structure
📂 Recognition/
│── detect_video.py        # Main script
│── sample_video.mp4       # Input video
│── yolov8n.pt             # Pretrained model (auto-downloads)
│── README.md              # Project documentation

💡 Future Improvements

Train YOLO on custom objects

Add object counting or tracking

Save detection results to output video files

🧑‍💻 Author

Asadullah Khan (アシム / Ashimu)
Junior developer learning AI and Computer Vision 🧠✨
Built with guidance, curiosity, and passion for coding ❤️
