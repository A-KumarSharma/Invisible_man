#Model Download  
#from ultralytics import  YOLO 
# model = YOLO ("yolo11n-seg.pt")
#
import cv2
import numpy as np 
from ultralytics import YOLO

model =  YOLO("yolo11n-seg.pt")

cap =cv2.VideoCapture(0)

print("Leave camera view for 3 seconds...")

for _ in range(90):
    ret, background = cap.read()

print("background captured!")

while True:
    ret,frame=cap.read()

    results = model(frame,verbose=False)

    output = frame.copy()

    for r in results:
        if r.masks in None:
            continue

        masks = r.masks.data.cpu().numpy()
        classes = r.boxes.cls.cpu().numpy()

        for mask, cls in zip(masks, classes):
            if int(cls) != 0:
                continue

            mask = cv2.resize(
                mask,
                (frame.shape[1], frame.shape[0])

            )


            mask = mask > 0.5


            output[mask] = background[mask]

    cv2.imshow("Invisible Man",output)

    key = cv2.waitkey(1)

    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()



