# Copyright 2026 robotry
# SPDX-License-Identifier: Apache-2.0
"""Turn 21 MediaPipe hand landmarks into a driving command.

Pure Python with no ROS or camera code, so it is easy to test and reuse.

Landmark indices (MediaPipe hand model):
    0 wrist
    1-4  thumb  (CMC, MCP, IP, tip)
    5-8  index  (MCP, PIP, DIP, tip)
    9-12 middle, 13-16 ring, 17-20 pinky

Fingers are judged by distances, not by screen x/y, so detection works with
either hand and with the hand tilted.
"""

import math

# (tip, pip) landmark index for index, middle, ring and pinky fingers
FINGERS = [(8, 6), (12, 10), (16, 14), (20, 18)]

# Gesture name -> (linear scale, angular scale), each in [-1, 1]
COMMANDS = {
    'forward': (1.0, 0.0),
    'left': (0.0, 1.0),
    'right': (0.0, -1.0),
    'backward': (-1.0, 0.0),
    'stop': (0.0, 0.0),
}

# Finger pattern (thumb, index, middle, ring, pinky) -> gesture
PATTERNS = {
    (0, 1, 0, 0, 0): 'forward',    # index finger up
    (1, 1, 0, 0, 0): 'forward',    # "L" shape, also forward
    (0, 1, 1, 0, 0): 'left',       # two fingers
    (0, 1, 1, 1, 0): 'right',      # three fingers
    (0, 1, 1, 1, 1): 'backward',   # four fingers, thumb folded
    (1, 1, 1, 1, 1): 'stop',       # open hand
    (0, 0, 0, 0, 0): 'stop',       # fist
}

GESTURE_HELP = [
    ('Index finger up', 'forward'),
    ('Two fingers (index + middle)', 'turn left'),
    ('Three fingers', 'turn right'),
    ('Four fingers, thumb folded', 'backward'),
    ('Open hand, fist, or no hand', 'stop'),
]


def _dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def finger_states(points):
    """Return (thumb, index, middle, ring, pinky) as 1 (up) or 0 (folded).

    points: list of 21 (x, y) tuples in any consistent unit.
    """
    if len(points) != 21:
        raise ValueError('expected 21 hand landmarks')
    wrist = points[0]
    palm = _dist(wrist, points[9]) or 1e-6

    # Thumb: up when its tip is well away from the base of the index finger.
    thumb = 1 if _dist(points[4], points[5]) / palm > 0.55 else 0

    # Other fingers: up when the tip is further from the wrist than the middle joint.
    others = [1 if _dist(points[tip], wrist) > _dist(points[pip], wrist) * 1.1 else 0
              for tip, pip in FINGERS]
    return (thumb, *others)


def classify(points):
    """Return the gesture name for a hand, or 'stop' if the pattern is unknown."""
    return PATTERNS.get(finger_states(points), 'stop')


class GestureFilter:
    """Accept a new gesture only after it has been seen `frames` times in a row.

    This stops the robot from twitching when the hand passes through other
    shapes while changing gesture.
    """

    def __init__(self, frames=3):
        self.frames = max(1, int(frames))
        self.current = 'stop'
        self._candidate = 'stop'
        self._count = 0

    def update(self, gesture):
        if gesture == self._candidate:
            self._count += 1
        else:
            self._candidate, self._count = gesture, 1
        # Stopping is always immediate, for safety.
        if gesture == 'stop' or self._count >= self.frames:
            self.current = gesture
        return self.current


def ramp(current, target, max_step):
    """Move current towards target by at most max_step."""
    if target > current:
        return min(target, current + max_step)
    return max(target, current - max_step)
