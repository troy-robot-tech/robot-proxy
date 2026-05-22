import ctypes
import enum
from abc import ABC
from abc import abstractmethod
from typing import List
from typing import Tuple


class ToolParam(ctypes.Structure):
    _fields_ = [("X", ctypes.c_double),
                ("Y", ctypes.c_double),
                ("Z", ctypes.c_double),
                ("A", ctypes.c_double),
                ("B", ctypes.c_double),
                ("C", ctypes.c_double),
                ("payloadMass", ctypes.c_double),
                ("payloadInertia", ctypes.c_double),
                ("payloadMassCenter_X", ctypes.c_double),
                ("payloadMassCenter_Y", ctypes.c_double),
                ("payloadMassCenter_Z", ctypes.c_double)]


@enum.verify(enum.UNIQUE)
class CoordType(enum.IntEnum):
    JOINT = 0
    SPACE = 1
    TOOL = 2
    CUSTOM = 3


@enum.verify(enum.UNIQUE)
class ModeType(enum.IntEnum):
    TEACH = 0
    REMOTE = 1
    RUN = 2


@enum.verify(enum.UNIQUE)
class ServoState(enum.IntEnum):
    STOP = 0
    READY = 1
    ERROR = 2
    RUNNING = 3


@enum.verify(enum.UNIQUE)
class RunningState(enum.IntEnum):
    STOP = 0
    PAUSE = 1
    RUNNING = 2


class SprayRobotClient(ABC):
    @abstractmethod
    def connect_robot(self, ip: str, port: str, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def disconnect_robot(self, robot_name: bytes, requires_reset: bool = False) -> int:
        pass

    @abstractmethod
    def get_connection_state(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def clear_error(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def set_servo_state(self, state: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def get_servo_state(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def get_current_position(self, coord: int, robot_name: bytes) -> List[float]:
        pass

    @abstractmethod
    def get_current_extra_position(self, robot_name: bytes) -> List[float]:
        pass

    @abstractmethod
    def set_servo_power_on(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def set_servo_power_off(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def get_robot_running_state(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def set_speed(self, speed: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def get_speed(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def set_current_coord(self, coord: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def get_current_coord(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def set_current_mode(self, mode: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def get_current_mode(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def set_global_variant(self, var_name: bytes, var_value: float, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def get_global_variant(self, var_name: bytes, robot_name: bytes) -> float:
        pass

    @abstractmethod
    def robot_move_j(self, pos: list, vel: int, coord: int, acc: int, dec: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def robot_move_l(self, pos: list, vel: int, coord: int, acc: int, dec: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def queue_motion_set_status(self, status: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def queue_motion_get_status(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def queue_motion_push_back_move_j_extra(self, pos: list, coord: int, vel: float, acc: float, dec: float, pl: int,
                                            tool_num: int, user_num: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def queue_motion_push_back_move_l_extra(self, pos: list, coord: int, vel: float, acc: float, dec: float, pl: int,
                                            tool_num: int, user_num: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def queue_motion_send_to_controller(self, size: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def queue_motion_stop(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def robot_start_jogging(self, axis: int, direction: bool, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def robot_stop_jogging(self, axis: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def set_digital_output(self, port: int, value: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def get_digital_output(self, robot_name: bytes) -> List[int]:
        pass

    @abstractmethod
    def get_digital_input(self, robot_name: bytes) -> List[int]:
        pass

    @abstractmethod
    def get_analog_input(self, robot_name: bytes) -> List[float]:
        pass

    @abstractmethod
    def set_analog_output(self, port: int, value: float, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def robot_extra_move_j(self, pos: list, vel: int, coord: int, acc: int, dec: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def robot_extra_move_l(self, pos: list, vel: int, coord: int, acc: int, dec: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def set_tool_hand_number(self, tool_num: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def get_tool_hand_number(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def set_tool_hand_param(self, tool_num: int, tool_param, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def get_tool_hand_param(self, tool_num: int, robot_name: bytes) -> List[float]:
        pass

    @abstractmethod
    def upload_job(self, file_path: str, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def job_sync_job_file(self) -> int:
        pass

    @abstractmethod
    def open_job(self, job_name: str, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def set_job_run_times(self, times: int, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def run_job(self, job_name: str, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def stop_job(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def job_get_current_line(self, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def job_delete(self, job_name: str, robot_name: bytes) -> int:
        pass

    @abstractmethod
    def get_current_line_speed_and_joint_speed(self, robot_name: bytes) -> Tuple[float, List[float], List[float]]:
        pass

    @abstractmethod
    def set_receive_error_or_warning_message_callback(self, robot_name: bytes, callback) -> int:
        pass
