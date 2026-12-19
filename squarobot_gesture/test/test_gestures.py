# Copyright 2026 robotry
# SPDX-License-Identifier: Apache-2.0
"""Tests for the gesture classifier, using synthetic hands."""

import math

import pytest
from squarobot_gesture.gestures import classify, finger_states, GestureFilter, ramp


def make_hand(thumb, index, middle, ring, pinky, angle=0.0, scale=100.0):
    """Build 21 landmarks for an upright hand, optionally rotated."""
    pts = [(0.0, 0.0)] * 21
    pts[0] = (0.0, 0.0)                       # wrist
    # Thumb: base on the side; extended points outwards, folded tucks onto the palm.
    pts[1], pts[2] = (-0.35, -0.25), (-0.55, -0.45)
    pts[3], pts[4] = ((-0.75, -0.65), (-0.95, -0.85)) if thumb else ((-0.45, -0.75), (-0.2, -0.85))
    for k, (x, up) in enumerate([(-0.3, index), (0.0, middle), (0.25, ring), (0.45, pinky)]):
        base = 5 + 4 * k
        pts[base] = (x, -1.0)                    # MCP
        pts[base + 1] = (x, -1.4)                # PIP
        if up:
            pts[base + 2], pts[base + 3] = (x, -1.7), (x, -2.0)
        else:                                    # curled back towards the palm
            pts[base + 2], pts[base + 3] = (x, -1.15), (x, -0.95)
    c, s = math.cos(angle), math.sin(angle)
    return [((x * c - y * s) * scale, (x * s + y * c) * scale) for x, y in pts]


@pytest.mark.parametrize('fingers, expected', [
    ((0, 1, 0, 0, 0), 'forward'),
    ((0, 1, 1, 0, 0), 'left'),
    ((0, 1, 1, 1, 0), 'right'),
    ((0, 1, 1, 1, 1), 'backward'),
    ((1, 1, 1, 1, 1), 'stop'),
    ((0, 0, 0, 0, 0), 'stop'),
    ((0, 0, 0, 0, 1), 'stop'),   # unknown shape -> stop
])
@pytest.mark.parametrize('angle', [0.0, 0.5, -0.6])
def test_classify(fingers, expected, angle):
    hand = make_hand(*fingers, angle=angle)
    assert finger_states(hand) == fingers
    assert classify(hand) == expected


def test_filter_needs_repeated_frames_but_stops_at_once():
    f = GestureFilter(frames=3)
    assert f.update('forward') == 'stop'
    assert f.update('forward') == 'stop'
    assert f.update('forward') == 'forward'
    assert f.update('left') == 'forward'
    assert f.update('stop') == 'stop'


def test_ramp():
    assert ramp(0.0, 1.0, 0.1) == pytest.approx(0.1)
    assert ramp(0.5, 0.0, 0.1) == pytest.approx(0.4)
    assert ramp(0.05, 0.0, 0.1) == 0.0
