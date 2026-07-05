import cv2
import os
from datetime import datetime

# Load Haarcascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Load images
path = 'image'
images = os.listdir(path)

names = []
for img in images:
    names.append(os.path.splitext(img)[0])

print("Names:", names)

# Attendance function
def markAttendance(name):
    with open('attendance.csv', 'r+') as f:
        data = f.readlines()
        nameList = [line.split(',')[0] for line in data]

        if name not in nameList:
            now = datetime.now()
            time = now.strftime('%H:%M:%S')
            f.write(f'\n{name},{time}')

# Start camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        name = names[0].upper()   # ⚠️ simple assumption (first image name)

        cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)
        cv2.putText(frame, name, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        markAttendance(name)

    cv2.imshow("Simple Attendance", frame)

    if cv2.waitKey(1) == 13:
        break

cap.release()
cv2.destroyAllWindows()