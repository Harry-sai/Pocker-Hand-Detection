# Poker Hand Detector (YOLOv8 + OpenCV)

Real-time playing-card detection with poker hand classification.

This project detects cards from a webcam feed using a YOLOv8 model (`playingCards.pt`) and then classifies the detected 5-card hand (e.g., `One Pair`, `Straight`, `Flush`) using custom poker logic.

Dataset source used for training:
https://universe.roboflow.com/augmented-startups/playing-cards-ow27d/dataset/3

## What This Project Does

- Detects playing cards in live video.
- Displays card class and confidence for each detected card.
- Selects the 5 strongest card detections.
- Predicts poker hand type from those 5 cards.
- Shows result directly on the video frame.

## Project Structure

```text
Project-pocker/
├── PockerHand_detector.py              # Main real-time detection + UI overlay
├── PockerHand_function.py              # Poker-hand ranking logic
├── Training_yolov8ipynb.ipynb          # Colab notebook for YOLOv8 training
├── playingCards.pt                     # Trained YOLOv8 weights used for inference (Not commited)
├── playingCards.zip                    # Dataset/archive artifact (Not commited)
├── Hand-Rankings-Cheat-Sheet-55.png    # Poker hand reference image
├── .gitignore                          # Ignore large/generated artifacts
└── data/
    ├── data.yaml                       # YOLO dataset config (classes + paths)
    ├── README.dataset.txt              # Dataset summary
    └── README.roboflow.txt             # Dataset/source notes
```

## File-by-File Explanation

### `PockerHand_detector.py`

Main runtime script:
- Opens webcam (`cv2.VideoCapture(0)`).
- Loads YOLO model from `Project-pocker/playingCards.pt`.
- Runs frame-by-frame inference.
- Draws bounding boxes and labels using `cvzone`.
- Filters low-confidence detections (`conf >= 0.5`).
- Keeps best detection per card label, then chooses top 5 cards.
- Calls `findPokerHand(hand)` and overlays result (`Your Hand: ...`).
- Press `q` to quit.

### `PockerHand_function.py`

Contains `findPokerHand(hand)`:
- Converts card strings (like `AH`, `10D`) into rank and suit lists.
- Applies poker rules:
  - Royal Flush
  - Straight Flush
  - Four of a Kind
  - Full House
  - Flush
  - Straight
  - Three of a Kind
  - Two Pair
  - One Pair
  - High Card
- Returns hand category as a string.

### `data/data.yaml`

YOLO dataset config:
- `train`, `val`, `test` image paths
- `nc: 52` classes
- exact class name list (`10C`, `10D`, ..., `QS`)

### `Training_yolov8ipynb.ipynb`

Google Colab notebook used for:
- Installing Ultralytics
- Running test prediction on sample image
- Training YOLOv8 on custom poker dataset

### `Hand-Rankings-Cheat-Sheet-55.png`

Reference chart for poker hand hierarchy.

### `playingCards.pt`

Trained model weights used by detector script.

## Local Inference Setup (Windows)

From project root (`d:\Deeplearning\Object_detection`):

```powershell
.\.venv\Scripts\python.exe -m pip install ultralytics opencv-python cvzone torch torchvision
.\.venv\Scripts\python.exe .\Project-pocker\PockerHand_detector.py
```

Controls:
- `q` -> quit window

## Training YOLOv8 on Google Colab

This follows your `Training_yolov8ipynb.ipynb` flow but with a clean, reproducible setup.

### 1) Upload dataset to Drive

Place dataset here:

```text
/content/drive/MyDrive/Dataset/Pocker_dataset/
```

Expected structure:

```text
Pocker_dataset/
├── data.yaml
├── train/images
├── train/labels
├── valid/images
├── valid/labels
├── test/images
└── test/labels
```

### 2) Mount Google Drive in Colab

```python
from google.colab import drive
drive.mount('/content/drive')
```

### 3) Install Ultralytics

```python
!pip install ultralytics
```

### 4) Update `data.yaml` paths for Colab

Edit `data.yaml` in Drive:
`/content/drive/MyDrive/Dataset/Pocker_dataset/data.yaml`

Use absolute paths:

```yaml
train: /content/drive/MyDrive/Dataset/Pocker_dataset/train/images
val: /content/drive/MyDrive/Dataset/Pocker_dataset/valid/images
test: /content/drive/MyDrive/Dataset/Pocker_dataset/test/images

nc: 52
names: ['10C', '10D', '10H', '10S', '2C', '2D', '2H', '2S', '3C', '3D', '3H', '3S', '4C', '4D', '4H', '4S', '5C', '5D', '5H', '5S', '6C', '6D', '6H', '6S', '7C', '7D', '7H', '7S', '8C', '8D', '8H', '8S', '9C', '9D', '9H', '9S', 'AC', 'AD', 'AH', 'AS', 'JC', 'JD', 'JH', 'JS', 'KC', 'KD', 'KH', 'KS', 'QC', 'QD', 'QH', 'QS']
```

Note:
- In your notebook, the train command uses `../content/...`; use `/content/...` instead.

### 5) Train from notebook (YOLOv8)

```python
!yolo task=detect mode=train model=yolov8l.pt data="/content/drive/MyDrive/Dataset/Pocker_dataset/data.yaml" epochs=50 imgsz=640
```

### 6) Output weights location

After training, best weights are typically saved at:

```text
/content/runs/detect/train/weights/best.pt
```

Copy `best.pt` to local project as:

```text
Project-pocker/playingCards.pt
```

## Notes and Recommendations

- Better webcam results come from good lighting and less background clutter.
- If extra cards are visible in frame, keep only the 5 cards you intend to evaluate.
- You can tune inference threshold by changing `conf >= 0.5` in detector script.
- For faster training/inference, replace `yolov8l.pt` with `yolov8n.pt` or `yolov8s.pt`.

## Dataset Credits

Dataset: **Playing Cards (v3)**
Author/Source: Augmented Startups via Roboflow Universe  
URL: https://universe.roboflow.com/augmented-startups/playing-cards-ow27d/dataset/3  
Learning Source : https://www.computervision.zone/courses/object-detection-course/
