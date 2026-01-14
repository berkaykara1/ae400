#!/usr/bin/env python3

import cv2

cap = cv2.VideoCapture(0, cv2.CAP_V4L2)   # force V4L2, not GStreamer
assert cap.isOpened()
if not cap.isOpened():
    raise RuntimeError("Cannot open camera")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imshow('Pi Camera', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
