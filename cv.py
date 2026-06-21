import cv2
import numpy as np

DISPLAY_WIDTH = 420
DISPLAY_HEIGHT = 315

def apply_black_and_white(frame):
    # Convert the frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Convert the grayscale frame back to BGR format
    black_white = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    
    return black_white

def apply_cartoon_effect(frame):
    # Smooth colors while preserving strong edges.
    color = cv2.bilateralFilter(frame, 9, 150, 150)
    color = cv2.bilateralFilter(color, 9, 150, 150)

    # Build a black edge mask from the grayscale image.
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 7)
    edges = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        9,
        2,
    )
    edges = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    # Keep the original colors, but flatten/smooth them into a cartoon style.
    return cv2.bitwise_and(color, edges)

def add_label(frame, label_text):
    # Create a copy of the frame to add the label
    labeled_frame = frame.copy()
    
    # Get frame dimensions
    height, width = labeled_frame.shape[:2]
    
    # Add a black background for the label at the top
    label_height = 30
    label_bg = np.zeros((label_height, width, 3), dtype=np.uint8)
    labeled_frame = np.vstack((label_bg, labeled_frame))
    
    # Put text on the label area
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.7
    color = (255, 255, 255)  # White text
    thickness = 2
    text_size = cv2.getTextSize(label_text, font, font_scale, thickness)[0]
    
    # Center the text
    x = (width - text_size[0]) // 2
    y = label_height - 8
    
    cv2.putText(labeled_frame, label_text, (x, y), font, font_scale, color, thickness)
    
    return labeled_frame 

# Open the default camera (usually the webcam)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

while True:
    # Capture frame-by-frame
    ret, frame = cap.read()

    if not ret:
        print("Error: Could not read frame.")
        break

    # Apply different effects.
    black_white = apply_black_and_white(frame)
    cartoon = apply_cartoon_effect(frame)

    # Resize all frames to the same display size so all three panels fit.
    panel_size = (DISPLAY_WIDTH, DISPLAY_HEIGHT)
    black_white = cv2.resize(black_white, panel_size)
    original = cv2.resize(frame, panel_size)
    cartoon = cv2.resize(cartoon, panel_size)
    
    # Add labels to each frame
    black_white_labeled = add_label(black_white, "Black & White")
    original_labeled = add_label(original, "Original")
    cartoon_labeled = add_label(cartoon, "Cartoon")
    
    # Combine the three frames horizontally using np.hstack().
    combined = np.hstack((black_white_labeled, original_labeled, cartoon_labeled))
    
    # Display the combined output in one window.
    cv2.imshow('Image Processing Pipeline', combined)
    
    # Exit the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the camera and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()
