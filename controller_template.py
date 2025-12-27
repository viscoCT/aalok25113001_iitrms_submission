def get_gear_ratio(x, v, slope, mu, track_info):

    # ---------------- CONSTANTS ----------------
    m = 70.0
    g = 9.81
    R = 0.35
    T_max = 100.0

    # ---------------- TARGET VELOCITY ----------------
    base_target_v = 2.0
    target_v = base_target_v * mu * (1 - slope)
    target_v = max(3.0, min(target_v, 8.0))

    # ---------------- CASE 1: ENERGY SAVING ----------------
    if (slope < -0.05 and v > 10.0) or (v > target_v):
        return 0.0

    # ---------------- CASE 2: STALL PREVENTION ----------------
    if slope > 0.05 and v < 0.5:
        return 3.5

    # ---------------- CASE 3: START / CRUISE INITIATION ----------------
    if abs(slope) <= 0.05 and v < target_v:
        return 1.8

    # ---------------- CASE 4: TRACTION-LIMITED CONTROL ----------------
    N = m * g
    F_traction_limit = mu * N * 0.85
    F_req = m * g * max(0.0, slope)

    F_to_apply = max(0.0, min(F_traction_limit, F_req))
    gear = (F_to_apply * R) / T_max

    return max(0.0, min(gear, 5.0))
