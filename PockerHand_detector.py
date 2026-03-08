from ultralytics import YOLO
import cv2
import cvzone 
import torch
from PockerHand_function import *

cap = cv2.VideoCapture(0) # For webcam
cap.set(3, 1024)
cap.set(4, 768)

#cap = cv2.VideoCapture("Video/bikes.mp4") # For video


model = YOLO("Project4-pocker/playingCards.pt")
device = 0 if torch.cuda.is_available() else "cpu"

classNames = ['10C', '10D', '10H', '10S',
              '2C', '2D', '2H', '2S',
              '3C', '3D', '3H', '3S',
              '4C', '4D', '4H', '4S',
              '5C', '5D', '5H', '5S',
              '6C', '6D', '6H', '6S',
              '7C', '7D', '7H', '7S',
              '8C', '8D', '8H', '8S',
              '9C', '9D', '9H', '9S',
              'AC', 'AD', 'AH', 'AS',
              'JC', 'JD', 'JH', 'JS',
              'KC', 'KD', 'KH', 'KS',
              'QC', 'QD', 'QH', 'QS']


while True:
    success,img = cap.read()
    if not success or img is None:
        break
    results = model.predict(source=img, stream=True, device=device)
    best_by_card = {}
    for r in results:
        boxes = r.boxes
        for box in boxes:
            
            #bounding box
            x1,y1,x2,y2 = map(int, box.xyxy[0])
            # cv2.rectangle(img,(x1,y1),(x2,y2),(255,0,255),3)
            w,h = x2-x1,y2-y1
            bbbox = x1,y1,w,h
            cvzone.cornerRect(img,bbbox,l=9,rt=2,colorR=(255,0,255))
            
            # confidence
            conf = float(box.conf[0])
            #class
            cls = int(box.cls[0])
            card_name = classNames[cls]
            cvzone.putTextRect(
                img,
                f"{card_name} {conf:.2f}",
                (max(0, x1), max(35, y1)),
                scale=1,
                thickness=1,
                colorR=(255,0,255),
                colorT=(255,255,255)
            )

            if conf >= 0.5:
                area = max(1, w * h)
                score = conf * area
                if card_name not in best_by_card or score > best_by_card[card_name]["score"]:
                    best_by_card[card_name] = {"score": score, "conf": conf}

    sorted_cards = sorted(
        best_by_card.items(),
        key=lambda item: item[1]["score"],
        reverse=True
    )
    hand = [card for card, _ in sorted_cards[:5]]

    result_pos = (30, 60)
    if len(hand) == 5:
        poker_result = findPokerHand(hand)
        cvzone.putTextRect(
            img,
            f"Your Hand: {poker_result}",
            result_pos,
            scale=2,
            thickness=2,
            colorR=(255,0,255),
            colorT=(255,255,255)
        )
    else:
        cvzone.putTextRect(
            img,
            f"Cards Found: {len(hand)} (need 5)",
            result_pos,
            scale=2,
            thickness=2,
            colorR=(0, 120, 255),
            colorT=(255,255,255)
        )
        
    cv2.imshow("Image",img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
