
import cv2
import mediapipe as mp
import numpy as np
import os
import time

# Camera
cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

# Canvas and drawing settings
canvas = None
draw_color = (0, 0, 255)
brush_size = 8
eraser_size = 35

undo_stack = []
redo_stack = []
max_history = 20

previous_x, previous_y = 0, 0
is_drawing = False
toolbar_active = False

os.makedirs("output", exist_ok=True)


def save_history():
    undo_stack.append(canvas.copy())

    if len(undo_stack) > max_history:
        undo_stack.pop(0)

    redo_stack.clear()


def undo():
    global canvas

    if undo_stack:
        redo_stack.append(canvas.copy())
        canvas = undo_stack.pop()
        print("Undo successful")


def redo():
    global canvas

    if redo_stack:
        undo_stack.append(canvas.copy())
        canvas = redo_stack.pop()
        print("Redo successful")


def save_drawing():
    filename = "output/drawing_" + str(int(time.time())) + ".png"

    white_bg = np.ones_like(canvas) * 255
    mask = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    mask = cv2.threshold(mask, 1, 255, cv2.THRESH_BINARY)[1]

    white_bg[mask > 0] = canvas[mask > 0]

    cv2.imwrite(filename, white_bg)
    print("Drawing saved:", filename)


def draw_toolbar(frame):
    global draw_color

    h, w, _ = frame.shape

    buttons = [
        ("RED", (0, 0, 255)),
        ("YELLOW", (0, 255, 255)),
        ("BLUE", (255, 0, 0)),
        ("GREEN", (0, 255, 0)),
        ("ERASER", (255, 255, 255)),
        ("CLEAR", (100, 100, 100)),
        ("SAVE", (0, 200, 0))
    ]

    button_width = w // len(buttons)

    for i, (name, color) in enumerate(buttons):
        x1 = i * button_width
        x2 = (i + 1) * button_width

        cv2.rectangle(frame, (x1, 0), (x2, 75), color, -1)
        cv2.putText(
            frame, name, (x1 + 8, 45),
            cv2.FONT_HERSHEY_SIMPLEX, 0.65,
            (0, 0, 0), 2
        )

    cv2.putText(
        frame, f"Brush: {brush_size}",
        (20, 110), cv2.FONT_HERSHEY_SIMPLEX,
        0.7, (255, 255, 255), 2
    )


while True:

    success, frame = cap.read()

    if not success:
        print("Camera not detected")
        break

    frame = cv2.flip(frame, 1)

    if canvas is None:
        canvas = np.zeros_like(frame)

    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    draw_toolbar(frame)

    if result.multi_hand_landmarks:

        for hand_landmarks in result.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            lm = hand_landmarks.landmark

            index_x = int(lm[8].x * w)
            index_y = int(lm[8].y * h)

            index_up = lm[8].y < lm[6].y
            middle_up = lm[12].y < lm[10].y

            # Two fingers up = toolbar selection
            selecting = index_up and middle_up and index_y < 100

            if selecting and not toolbar_active:

                button_width = w // 7
                selected = min(index_x // button_width, 6)

                if selected == 0:
                    draw_color = (0, 0, 255)

                elif selected == 1:
                    draw_color = (0, 255, 255)

                elif selected == 2:
                    draw_color = (255, 0, 0)

                elif selected == 3:
                    draw_color = (0, 255, 0)

                elif selected == 4:
                    draw_color = (0, 0, 0)

                elif selected == 5:
                    save_history()
                    canvas = np.zeros_like(frame)
                    print("Canvas cleared")

                elif selected == 6:
                    save_drawing()

            toolbar_active = selecting

            # One finger up = drawing
            if index_up and not middle_up:

                if not is_drawing:
                    save_history()
                    is_drawing = True

                if previous_x == 0 and previous_y == 0:
                    previous_x, previous_y = index_x, index_y

                thickness = (
                    eraser_size
                    if draw_color == (0, 0, 0)
                    else brush_size
                )

                cv2.line(
                    canvas,
                    (previous_x, previous_y),
                    (index_x, index_y),
                    draw_color,
                    thickness
                )

                previous_x, previous_y = index_x, index_y

            else:
                previous_x, previous_y = 0, 0
                is_drawing = False

    else:
        previous_x, previous_y = 0, 0
        is_drawing = False
        toolbar_active = False

    # Combine camera and drawing
    output = cv2.add(frame, canvas)

    cv2.putText(
        output,
        "U: Undo | Y: Redo | S: Save | C: Clear | +/-: Brush | Q: Exit",
        (15, h - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        2
    )

    cv2.imshow("Virtual Air Canvas - Professional Edition", output)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break

    elif key == ord('u'):
        undo()

    elif key == ord('y'):
        redo()

    elif key == ord('s'):
        save_drawing()

    elif key == ord('c'):
        save_history()
        canvas = np.zeros_like(frame)
        print("Canvas cleared")

    elif key in (ord('+'), ord('=')):
        brush_size = min(brush_size + 2, 40)
        print("Brush size:", brush_size)

    elif key == ord('-'):
        brush_size = max(brush_size - 2, 2)
        print("Brush size:", brush_size)


cap.release()
cv2.destroyAllWindows()
hands.close()
