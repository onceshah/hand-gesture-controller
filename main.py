import cv2
from hand_tracker import HandTracker
from gesture_logic import (
    get_states,
    is_volume_up,
    is_volume_down,
    is_palm,
    is_show_desktop
)
from action_controller import ActionController


cap = cv2.VideoCapture(0)
tracker = HandTracker()
actions = ActionController()

active_mode = None          
last_one_shot = None       



while True:
    success, frame = cap.read()
    if not success:
        break

    frame, landmarks = tracker.detect(frame)
    label = "IDLE"

    if landmarks:
        states = get_states(landmarks)

   

        if is_volume_up(states):
            actions.volume_up()
            active_mode = "VOLUME"
            label = "VOLUME UP"

        elif is_volume_down(states):
            actions.volume_down()
            active_mode = "VOLUME"
            label = "VOLUME DOWN"

      
        elif active_mode is None:

        
            if is_palm(states):
                if last_one_shot != "PALM":
                    actions.screenshot()
                    last_one_shot = "PALM"
                label = "SCREENSHOT"

      
            elif is_show_desktop(states):
                if last_one_shot != "DESKTOP":
                    actions.show_desktop()
                    last_one_shot = "DESKTOP"
                label = "SHOW DESKTOP"

            else:
                last_one_shot = None

  
        if (
            not states["index"]
            and not states["middle"]
            and not states["ring"]
            and not states["pinky"]
        ):
            active_mode = None

    else:
        last_one_shot = None
        active_mode = None


    cv2.putText(
        frame,
        label,
        (30, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.1,
        (0, 255, 0),
        3
    )

    cv2.imshow("Gesture Control System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
