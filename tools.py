import os
import datetime
import psutil
import pyautogui

def change_volume(direction: str) -> str:
    """Change laptop volume. direction is 'up', 'down' or 'mute'."""
    keys = {"up": "volumeup", "down": "volumedown", "mute": "volumemute"}
    if direction not in keys:
        return "Unknown direction"
    pyautogui.press(keys[direction], presses=1 if direction == "mute" else 5)
    return "Done"

def take_screenshot() -> str:
    """Take a screenshot and save it."""
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
    os.makedirs(folder, exist_ok=True)
    name = datetime.datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"
    pyautogui.screenshot(os.path.join(folder, name))
    return "Saved in screenshots folder"

def get_battery() -> str:
    """Get laptop battery percentage and charging status."""
    battery = psutil.sensors_battery()
    if battery is None:
        return "Battery info not available"
    status = "charging" if battery.power_plugged else "not charging"
    return f"{battery.percent}% and {status}"