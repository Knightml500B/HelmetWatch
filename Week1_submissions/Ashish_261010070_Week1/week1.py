import cv2 as cv
import numpy as np

def rescaleFrame(frame, scale = 0.75):
    '''To rescale so image/video doesn't go out of frame, this function works for Image, Video, Live Video'''
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)

    dimensions = (width, height)
    return cv.resize(frame, dimensions, interpolation = cv.INTER_AREA)

capture = cv.VideoCapture("videos/cat.mp4")




# Match source FPS (fallback to 30 if unavailable) and get resized frame dimensions
fps = capture.get(cv.CAP_PROP_FPS)
if fps <= 0:
    fps = 30.0

isTrue, first_frame = capture.read()
if not isTrue:
    capture.release()
    raise RuntimeError("Could not read video from videos/cat.mp4")

first_resized = rescaleFrame(first_frame, scale = 0.45)
out_height, out_width, _ = first_resized.shape

# Create VideoWriter: (filename, fourcc, fps, (width, height))
fourcc = cv.VideoWriter_fourcc(*'mp4v')
out = cv.VideoWriter("videos/cat_labeled.mp4", fourcc, fps, (out_width, out_height))

# Reset video back to frame 0 so the first frame isn't skipped
capture.set(cv.CAP_PROP_POS_FRAMES, 0)




while True:
    isTrue, frame = capture.read()

    frame_resized = rescaleFrame(frame, scale = 0.45)
    # cv.imshow("Cat Video", frame)
    # cv.imshow("Video resized", frame_resized)


    # 1. Drawing Rectangle

    # cv.rectangle(frame_resized, (100,350), (400,450), (255,255,255), thickness = -1)
    # cv.imshow("Rectangle", frame_resized)

    # 2. Writing frame number and time on each frame

    # Get current frame number (1-based) and elapsed time in seconds
    frame_num = int(capture.get(cv.CAP_PROP_POS_FRAMES))
    time_sec = capture.get(cv.CAP_PROP_POS_MSEC) / 1000.0

    label = f"Frame: {frame_num} | Time: {time_sec:.2f}s"

    # dark Rectangle box behind text for readability
    cv.rectangle(frame_resized, (10, 10), (320, 65), (0, 0, 0), thickness = -1)

    # Write text onto the frame: (img, text, bottom-left origin, font, scale, color, thickness)
    cv.putText(frame_resized, label, (18, 46), cv.FONT_HERSHEY_SIMPLEX, 0.85, (255, 255, 255), 2)
    

    # Write each processed frame to the output file
    out.write(frame_resized)

    cv.imshow("Frame Info", frame_resized)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()
out.release()
cv.destroyAllWindows()
