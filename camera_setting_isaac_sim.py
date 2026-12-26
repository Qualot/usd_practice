## Written by ChatGPT. 
## Executed in Isaac Sim to change camera navigation to SolidWorks style.

import carb.settings

settings = carb.settings.get_settings()

path = "/exts/omni.kit.viewport.window/bindings/camera"

# Backup original settings
original_bindings = settings.get(path)

# SolidWorks-style camera navigation
bindings = dict(original_bindings or {})

bindings.update({
    "TumbleGesture": "MiddleButton",
    "PanGesture": "Ctrl MiddleButton",
    "ZoomGesture": "Shift MiddleButton",
    "ZoomScrollGesture": "Any",
    "LookGesture": "RightButton",
    "FlightMode": "RightButton",
    "FlightSpeedGesture": "RightButton",
})

settings.set(path, {})
settings.set(path, bindings)

print("SolidWorks camera navigation enabled.")
print(settings.get(path))
