import time
import math

def calculate_speed(track_id, x, y, position_dict):
    curr_time = time.time()
    if track_id in position_dict:
        prev_x, prev_y, prev_time = position_dict[track_id]
        dist = math.sqrt((x - prev_x)**2 + (y - prev_y)**2)
        dt = curr_time - prev_time
        speed = dist / dt if dt > 0 else 0
    else:
        speed = 0
    position_dict[track_id] = (x, y, curr_time)
    return speed
