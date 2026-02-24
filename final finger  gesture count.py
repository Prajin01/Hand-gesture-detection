import cv2
import mediapipe as mp
import numpy as np

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, 
                      max_num_hands=2,  # Changed to detect up to 2 hands
                      min_detection_confidence=0.5, 
                      min_tracking_confidence=0.5)
mp_drawing = mp.solutions.drawing_utils

# Initialize webcam
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        continue
        
    # Flip the frame horizontally for a mirror effect
    frame = cv2.flip(frame, 1)
    
    # Convert the BGR image to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Process the frame with MediaPipe Hands
    results = hands.process(rgb_frame)
    
    # Initialize finger count and handedness
    finger_count = 0
    handedness = ""
    
    if results.multi_hand_landmarks:
        for hand_idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
            # Get handedness (left or right)
            if results.multi_handedness:
                handedness_info = results.multi_handedness[hand_idx]
                handedness = handedness_info.classification[0].label
            
            # Get hand landmarks
            landmarks = hand_landmarks.landmark
            
            # Get hand landmarks coordinates
            thumb_tip = landmarks[mp_hands.HandLandmark.THUMB_TIP]
            index_tip = landmarks[mp_hands.HandLandmark.INDEX_FINGER_TIP]
            middle_tip = landmarks[mp_hands.HandLandmark.MIDDLE_FINGER_TIP]
            ring_tip = landmarks[mp_hands.HandLandmark.RING_FINGER_TIP]
            pinky_tip = landmarks[mp_hands.HandLandmark.PINKY_TIP]
            
            # Get corresponding finger MCP joints
            thumb_mcp = landmarks[mp_hands.HandLandmark.THUMB_MCP]
            index_mcp = landmarks[mp_hands.HandLandmark.INDEX_FINGER_MCP]
            middle_mcp = landmarks[mp_hands.HandLandmark.MIDDLE_FINGER_MCP]
            ring_mcp = landmarks[mp_hands.HandLandmark.RING_FINGER_MCP]
            pinky_mcp = landmarks[mp_hands.HandLandmark.PINKY_MCP]
            
            # Check if fingers are extended
            fingers = []
            
            # Thumb (different logic for left vs right hand)
            if handedness == "Right":
                thumb_extended = thumb_tip.x < thumb_mcp.x
            else:
                thumb_extended = thumb_tip.x > thumb_mcp.x
            fingers.append(1 if thumb_extended else 0)
            
            # Other fingers (compare y coordinates)
            if index_tip.y < index_mcp.y:
                fingers.append(1)
            else:
                fingers.append(0)
                
            if middle_tip.y < middle_mcp.y:
                fingers.append(1)
            else:
                fingers.append(0)
                
            if ring_tip.y < ring_mcp.y:
                fingers.append(1)
            else:
                fingers.append(0)
                
            if pinky_tip.y < pinky_mcp.y:
                fingers.append(1)
            else:
                fingers.append(0)
            
            # Count extended fingers for this hand
            current_finger_count = sum(fingers)
            finger_count = current_finger_count  # Shows count for most recent hand
            
            # Draw hand landmarks
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Display handedness and finger count for each hand
            wrist = landmarks[mp_hands.HandLandmark.WRIST]
            cv2.putText(frame, f"{handedness}: {current_finger_count}", 
                        (int(wrist.x * frame.shape[1]), int(wrist.y * frame.shape[0]) - 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    
    # Display overall finger count and hand information
    cv2.putText(frame, f"Hand: {handedness}", (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(frame, f"Fingers: {finger_count}", (10, 70), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    # Display the frame
    cv2.imshow('Finger Counter with Handedness', frame)
    
    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
