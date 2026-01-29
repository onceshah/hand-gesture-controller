import math


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def finger_extended(tip, palm, thresh=0.18):
    return dist(tip, palm) > thresh


def get_states(landmarks):
    palm = landmarks[0]
    return {
        "thumb": finger_extended(landmarks[4], palm),
        "index": finger_extended(landmarks[8], palm),
        "middle": finger_extended(landmarks[12], palm),
        "ring": finger_extended(landmarks[16], palm),
        "pinky": finger_extended(landmarks[20], palm),
    }


def is_volume_up(states):
    return (
        states["index"]
        and not states["middle"]
        and not states["ring"]
        and not states["pinky"]
    )


def is_volume_down(states):
    return (
        states["index"]
        and states["middle"]
        and not states["ring"]
        and not states["pinky"]
    )

def is_palm(states):
    return (
        states["thumb"]
        and states["index"]
        and states["middle"]
        and states["ring"]
        and states["pinky"]
    )


def is_show_desktop(states):
    return (
        states["thumb"]
        and states["index"]
        and states["pinky"]
        and not states["middle"]
        and not states["ring"]
    )
