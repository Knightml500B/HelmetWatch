import cv2 as cv

input_vid = "sample1.mp4"
output_vid = "output1.mp4"

cap = cv.VideoCapture(input_vid)
if not cap.isOpened():
    raise RuntimeError(f"Could not open video: {input_vid}")

width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv.CAP_PROP_FPS)
#resetting frame rate to 30fps in case file is corrupted
if fps <= 0:
    fps = 30.0

fourcc = cv.VideoWriter_fourcc(*"mp4v")
out = cv.VideoWriter(output_vid, fourcc, fps, (width, height))

frame_no = 0
font = cv.FONT_HERSHEY_SIMPLEX

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # making the rectangle
    top_left_pt = (int(width * 0.1), int(height * 0.1))
    bottom_right_pt = (int(width * 0.9), int(height * 0.9))
    cv.rectangle(frame, top_left_pt, bottom_right_pt, (0, 255, 0), 3)
    #defining the timestamp variable
    time_stamp = frame_no / fps
    #printing out the text
    label = f"Frame: {frame_no} | Time: {time_stamp:.2f}s"
    cv.putText(frame, label, (20, height-20), font, 0.8, (255, 255, 255), 2)

    out.write(frame)

    frame_no += 1

cap.release()
out.release()
print("Done processing video!!")