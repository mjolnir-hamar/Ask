from .arm_security_system import ArmSecuritySystem
from .disarm_security_system import DisarmSecuritySystem
from .change_light_color import ChangeLightColor
from .get_devices import GetDevices
from .toggle_light import ToggleLight


HOME_ASSISTANT_TOOLS = [
    ArmSecuritySystem,
    DisarmSecuritySystem,
    ChangeLightColor,
    GetDevices,
    ToggleLight
]
