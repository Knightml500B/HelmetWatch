Passing y = -20 to cv2.putText pushed the label above the top edge of the frame; changing it to height - 20 placed it at the bottom-left. 
I also fixed a RuntimeError: Could not open video path mismatch by running the script from the video's directory.
