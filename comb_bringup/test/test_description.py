"""Check that installed robot geometry, control resources and wheel names agree."""
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

from ament_index_python.packages import get_package_share_directory
import yaml


def share(package):
    return Path(get_package_share_directory(package))


def test_installed_description():
    config = share("comb_controllers") / "config" / "controllers.yaml"
    xacro = share("comb_description") / "urdf" / "comb.xacro"
    urdf = ET.fromstring(subprocess.check_output(["xacro", str(xacro)]))
    params = yaml.safe_load(config.read_text())["comb_velocity_controller"]["ros__parameters"]
    left, right = params["left_wheel_names"], params["right_wheel_names"]
    assert len(left) == len(right) == 2 and len(set(left + right)) == 4
    for name in left + right:
        assert urdf.find(f"joint[@name='{name}']") is not None, name
        wheel = urdf.find(f"ros2_control/joint[@name='{name}']")
        assert wheel is not None and wheel.find("command_interface[@name='velocity']") is not None, name
        assert wheel.find("state_interface[@name='velocity']") is not None, name
    for mesh in urdf.findall(".//mesh"):
        uri = mesh.attrib["filename"]
        package, path = uri.removeprefix("package://").split("/", 1)
        assert (share(package) / path).is_file(), uri
    # Simulator parts belong to comb_simulation, not to the robot.
    assert urdf.find("gazebo") is None
    assert urdf.findtext("ros2_control/hardware/plugin") == "mock_components/GenericSystem"
