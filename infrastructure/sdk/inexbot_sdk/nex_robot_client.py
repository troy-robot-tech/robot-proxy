from troy_common.util import env_utils

if not env_utils.bool_env("MOCK_ROBOT_CONTROL", False):
    import infrastructure.sdk.inexbot_sdk.nrc_interface as nrc
import logging
from typing import List, Tuple

from domain.spray_robot.client import SprayRobotClient

logger = logging.getLogger(__name__)


class Result:
    EXCEPTION = -5
    OPERATION_NOT_ALLOWED = -4
    PARAM_ERR = -3
    DISCONNECT = -2
    RECEIVE_FAILED = -1
    SUCCESS = 0


class NexRobotClient(SprayRobotClient):

    def __init__(self):
        self.socket_fd = -1

    def connect_robot(self, ip: str, port: str, robot_name: bytes) -> int:
        socket_fd = nrc.connect_robot(ip, port)
        self.socket_fd = socket_fd
        return 0 if socket_fd != -1 else -1

    def disconnect_robot(self, robot_name: bytes, requires_reset: bool = False) -> int:
        return nrc.disconnect_robot(self.socket_fd)

    def get_connection_state(self, robot_name: bytes) -> int:
        return nrc.get_connection_status(self.socket_fd)

    def clear_error(self, robot_name: bytes) -> int:
        return nrc.clear_error(self.socket_fd)

    def set_servo_state(self, state: int, robot_name: bytes) -> int:
        return nrc.set_servo_state(self.socket_fd, state)

    def get_servo_state(self, robot_name: bytes) -> int:
        res, state = nrc.get_servo_state(self.socket_fd, 0)
        return state

    def get_current_position(self, coord: int, robot_name: bytes) -> List[float]:
        position = nrc.VectorDouble()
        nrc.get_current_position(self.socket_fd, coord, position)  # 获取位置 (7 bit)
        return list(position)

    def get_current_extra_position(self, robot_name: bytes) -> List[float]:
        extra_position = nrc.VectorDouble()
        nrc.get_current_extra_position(self.socket_fd, extra_position)
        return list(extra_position)

    def set_servo_power_on(self, robot_name: bytes) -> int:
        return nrc.set_servo_poweron(self.socket_fd)

    def set_servo_power_off(self, robot_name: bytes) -> int:
        return nrc.set_servo_poweroff(self.socket_fd)

    def get_robot_running_state(self, robot_name: bytes) -> int:
        res, state = nrc.get_robot_running_state(self.socket_fd, 0)
        return state

    def set_speed(self, speed: int, robot_name: bytes) -> int:
        return nrc.set_speed(self.socket_fd, speed)

    def get_speed(self, robot_name: bytes) -> int:
        res, speed = nrc.get_speed(self.socket_fd, 0)
        return speed

    def set_current_coord(self, coord: int, robot_name: bytes) -> int:
        return nrc.set_current_coord(self.socket_fd, coord)

    def get_current_coord(self, robot_name: bytes) -> int:
        res, coord = nrc.get_current_coord(self.socket_fd, 0)
        return coord

    def set_current_mode(self, mode: int, robot_name: bytes) -> int:
        return nrc.set_current_mode(self.socket_fd, mode)

    def get_current_mode(self, robot_name: bytes) -> int:
        res, mode = nrc.get_current_mode(self.socket_fd, 0)
        return mode

    def set_global_variant(self, var_name: bytes, var_value: float, robot_name: bytes) -> int:
        return nrc.set_global_variant(self.socket_fd, var_name.decode(), var_value)

    def get_global_variant(self, var_name: bytes, robot_name: bytes) -> float:
        res, variant = nrc.get_global_variant(self.socket_fd, var_name.decode(), 0)
        return variant

    def robot_move_j(self, pos: list, vel: int, coord: int, acc: int, dec: int, robot_name: bytes) -> int:
        cmd = nrc.MoveCmd()
        target_pos = [pos[0], pos[1], pos[2], pos[3], pos[4], pos[5], 0]
        cmd.targetPosValue = nrc.VectorDouble(target_pos)
        cmd.coord = coord
        cmd.velocity = vel
        cmd.acc = acc
        cmd.dec = dec
        cmd.pl = 0
        cmd.toolNum = 0
        cmd.userNum = 0
        return nrc.robot_movej(self.socket_fd, cmd)

    def robot_move_l(self, pos: list, vel: int, coord: int, acc: int, dec: int, robot_name: bytes) -> int:
        cmd = nrc.MoveCmd()
        target_pos = [pos[0], pos[1], pos[2], pos[3], pos[4], pos[5], 0]
        cmd.targetPosValue = nrc.VectorDouble(target_pos)
        cmd.coord = coord
        cmd.velocity = vel
        cmd.acc = acc
        cmd.dec = dec
        cmd.pl = 0
        cmd.toolNum = 0
        cmd.userNum = 0
        return nrc.robot_movel(self.socket_fd, cmd)

    def queue_motion_set_status(self, status: int, robot_name: bytes) -> int:
        return nrc.queue_motion_set_status(self.socket_fd, status == 1)

    def queue_motion_get_status(self, robot_name: bytes) -> int:
        res, status = nrc.queue_motion_get_status(self.socket_fd, False)
        return 1 if status else 0

    def queue_motion_push_back_move_j_extra(self, pos: list, coord: int, vel: float, acc: float, dec: float, pl: int,
                                            tool_num: int, user_num: int, robot_name: bytes) -> int:
        cmd = nrc.MoveCmd()
        target_pos = [pos[0], pos[1], pos[2], pos[3], pos[4], pos[5], 0, pos[6], pos[7], 0, 0, 0, 0, 0]
        cmd.targetPosValue = nrc.VectorDouble(target_pos)
        cmd.coord = coord
        cmd.velocity = vel
        cmd.acc = acc
        cmd.dec = dec
        cmd.pl = pl
        cmd.toolNum = tool_num
        cmd.userNum = user_num
        nrc.queue_motion_push_back_moveJ_extra(self.socket_fd, cmd)

    def queue_motion_push_back_move_l_extra(self, pos: list, coord: int, vel: float, acc: float, dec: float, pl: int,
                                            tool_num: int, user_num: int, robot_name: bytes) -> int:
        cmd = nrc.MoveCmd()
        target_pos = [pos[0], pos[1], pos[2], pos[3], pos[4], pos[5], 0, pos[6], pos[7], 0, 0, 0, 0, 0]
        cmd.targetPosValue = nrc.VectorDouble(target_pos)
        cmd.coord = coord
        cmd.velocity = vel
        cmd.acc = acc
        cmd.dec = dec
        cmd.pl = pl
        cmd.toolNum = tool_num
        cmd.userNum = user_num
        nrc.queue_motion_push_back_moveL_extra(self.socket_fd, cmd)

    def queue_motion_send_to_controller(self, size: int, robot_name: bytes) -> int:
        return nrc.queue_motion_send_to_controller(self.socket_fd, size)

    def queue_motion_stop(self, robot_name: bytes) -> int:
        return nrc.queue_motion_stop(self.socket_fd)

    def robot_start_jogging(self, axis: int, direction: bool, robot_name: bytes) -> int:
        return nrc.robot_start_jogging(self.socket_fd, axis, direction)

    def robot_stop_jogging(self, axis: int, robot_name: bytes) -> int:
        return nrc.robot_stop_jogging(self.socket_fd, axis)

    def set_digital_output(self, port: int, value: int, robot_name: bytes) -> int:
        return nrc.set_digital_output(self.socket_fd, port, value)

    def get_digital_output(self, robot_name: bytes) -> List[int]:
        output = nrc.VectorInt()
        nrc.get_digital_output(self.socket_fd, output)
        return list(output)

    def get_digital_input(self, robot_name: bytes) -> List[int]:
        inp = nrc.VectorInt()
        nrc.get_digital_input(self.socket_fd, inp)
        return list(inp)

    def get_analog_input(self, robot_name: bytes) -> List[float]:
        ain = nrc.VectorDouble()
        nrc.get_analog_input(self.socket_fd, ain)
        return list(ain)

    def set_analog_output(self, port: int, value: float, robot_name: bytes) -> int:
        return nrc.set_analog_output(self.socket_fd, port, value)

    def robot_extra_move_j(self, pos: list, vel: int, coord: int, acc: int, dec: int, robot_name: bytes) -> int:
        cmd = nrc.MoveCmd()
        target_pos = [pos[0], pos[1], pos[2], pos[3], pos[4], pos[5], 0, pos[6], pos[7], 0, 0, 0, 0, 0]
        cmd.targetPosValue = nrc.VectorDouble(target_pos)
        cmd.coord = coord
        cmd.velocity = vel
        cmd.acc = acc
        cmd.dec = dec
        cmd.pl = 0
        cmd.toolNum = 0
        cmd.userNum = 0
        return nrc.robot_extra_movej(self.socket_fd, cmd)

    def robot_extra_move_l(self, pos: list, vel: int, coord: int, acc: int, dec: int, robot_name: bytes) -> int:
        cmd = nrc.MoveCmd()
        target_pos = [pos[0], pos[1], pos[2], pos[3], pos[4], pos[5], 0, pos[6], pos[7], 0, 0, 0, 0, 0]
        cmd.targetPosValue = nrc.VectorDouble(target_pos)
        cmd.coord = coord
        cmd.velocity = vel
        cmd.acc = acc
        cmd.dec = dec
        cmd.pl = 0
        cmd.toolNum = 0
        cmd.userNum = 0
        return nrc.robot_extra_movel(self.socket_fd, cmd)

    def set_tool_hand_number(self, tool_num: int, robot_name: bytes) -> int:
        return nrc.set_tool_hand_number(self.socket_fd, tool_num)

    def get_tool_hand_number(self, robot_name: bytes) -> int:
        res, tool_num = nrc.get_tool_hand_number(self.socket_fd, 0)
        return tool_num

    def set_tool_hand_param(self, tool_num: int, tool_param, robot_name: bytes) -> int:
        param = nrc.ToolParam()
        param.X = tool_param[0]
        param.Y = tool_param[1]
        param.Z = tool_param[2]
        # param.A = tool_param[3]
        # param.B = tool_param[4]
        # param.C = tool_param[5]
        param.A = 0
        param.B = 0
        param.C = 0
        return nrc.set_tool_hand_param(self.socket_fd, tool_num, param)

    def get_tool_hand_param(self, tool_num: int, robot_name: bytes) -> List[float]:
        param = nrc.ToolParam()
        nrc.get_tool_hand_param(self.socket_fd, tool_num, param)
        return [param.X, param.Y, param.Z, param.A, param.B, param.C]

    def upload_job(self, file_path: str, robot_name: bytes) -> int:
        return nrc.job_upload_by_file(self.socket_fd, file_path)

    def job_sync_job_file(self) -> int:
        return nrc.job_sync_job_file(self.socket_fd)

    def open_job(self, job_name: str, robot_name: bytes) -> int:
        return nrc.job_open(self.socket_fd, job_name)

    def set_job_run_times(self, times: int, robot_name: bytes) -> int:
        return nrc.job_run_times(self.socket_fd, times)

    def run_job(self, job_name: str, robot_name: bytes) -> int:
        return nrc.job_run(self.socket_fd, job_name)

    def stop_job(self, robot_name: bytes) -> int:
        return nrc.job_stop(self.socket_fd)

    def job_get_current_line(self, robot_name: bytes) -> int:
        res, line = nrc.job_get_current_line(self.socket_fd, 0)
        return line

    def job_delete(self, job_name: str, robot_name: bytes) -> int:
        return nrc.job_delete(self.socket_fd, job_name)

    def get_current_line_speed_and_joint_speed(self, robot_name: bytes) -> Tuple[float, List[float], List[float]]:
        joint_speed = nrc.VectorDouble()
        joint_speed_sync = nrc.VectorDouble()
        res, line_speed = nrc.get_curretn_line_speed_and_joint_speed(self.socket_fd, 0, joint_speed, joint_speed_sync)
        return line_speed, list(joint_speed), list(joint_speed_sync)

    def set_receive_error_or_warning_message_callback(self, robot_name: bytes, callback) -> int:
        return nrc.set_receive_error_or_warnning_message_callback(self.socket_fd, callback)
