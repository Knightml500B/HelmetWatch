import cv2

input_path = "sample_video.mp4"  
output_path = "output_video.mp4"

cap = cv2.VideoCapture(input_path)

if not cap.isOpened():
    print(f"Error: Could not open video file '{input_path}'")
    exit()

frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

if fps <= 0:
    fps = 30.0

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_path, fourcc, fps, (frame_width, frame_height))

frame_number = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break 

    frame_number += 1

    elapsed_seconds = frame_number / fps
    minutes = int(elapsed_seconds // 60)
    seconds = elapsed_seconds % 60
    timestamp_str = f"Time: {minutes:02d}:{seconds:05.2f}"
    frame_str = f"Frame: {frame_number}"

    start_point = (50, 50)
    end_point = (250, 250)
    color = (0, 255, 0)  
    thickness = 3
    cv2.rectangle(frame, start_point, end_point, color, thickness)

    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(frame, frame_str, (30, 40), font, 0.8, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.putText(frame, timestamp_str, (30, 80), font, 0.8, (0, 255, 255), 2, cv2.LINE_AA)

    out.write(frame)

    cv2.imshow("Processed Video", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
out.release()
cv2.destroyAllWindows()
print(f"Processing complete! Saved to '{output_path}'")