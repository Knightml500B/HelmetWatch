import time
import cv2 as cv

i = input("Enter video path to open (.avi) or type 0 for webcam: ")
if i == "0":
    i = 0

cap = cv.VideoCapture(i)
h, w = (720, 1280)

cap.set(cv.CAP_PROP_FRAME_HEIGHT, h)
cap.set(cv.CAP_PROP_FRAME_WIDTH, w)

if not cap.isOpened():
    print("Cannot open camera" if cap == 0 else "Can't open video file")
    exit()

fps = cap.get(cv.CAP_PROP_FPS)

out = cv.VideoWriter("vid1.avi", cv.VideoWriter_fourcc(*'DIVX'), fps, (1280, 720))

f_n = 0
tick = cv.getTickCount()
t = 0

while True:
    f_n += 1
    ret, frame = cap.read()
 
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break
    
    frame = cv.putText(frame, f"Time: {t:0.0f}s", (0,685), fontFace=cv.FONT_HERSHEY_SIMPLEX, color=3, fontScale=1)
    frame = cv.putText(frame, f"Frame: {f_n}", (0,710), fontFace=cv.FONT_HERSHEY_SIMPLEX, color=3, fontScale=1)

    frame = cv.rectangle(frame, (100, 100), (400, 400), (0, 0, 255))
    
    out.write(frame)
    cv.imshow("CV Test", frame)
    
    if cv.waitKey(1) == ord('q'):
        break
    t += (cv.getTickCount() - tick)/cv.getTickFrequency()
    tick = cv.getTickCount()

cap.release()
out.release()
cv.destroyAllWindows()