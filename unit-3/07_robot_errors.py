class RobotError(Exception):
    """Base class for every robot fault."""

class LowBatteryError(RobotError):
    pass

class ObstacleError(RobotError):
    pass

def step(battery, distance):
    if battery < 10:
        raise LowBatteryError(f"battery {battery}%")
    if distance < 5:
        raise ObstacleError(f"obstacle {distance} cm")
    return "moved"

for battery, distance in [(90, 50), (5, 50), (80, 3)]:
    try:
        print(step(battery, distance))
    except RobotError as e:
        print(f"{type(e).__name__}: {e}")
