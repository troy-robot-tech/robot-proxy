import logging

from troy_common.grpc.grpc_handler import GRPCServerErrorHandlerMetaClass

from infrastructure.sdk.inexbot_sdk.nex_robot_client import NexRobotClient
from protos.troy.spray_robot_proxy import spray_robot_proxy_service_pb2_grpc
from protos.troy.spray_robot_proxy.spray_robot_proxy_service_pb2 import DoubleListResponse
from protos.troy.spray_robot_proxy.spray_robot_proxy_service_pb2 import DoubleValueResponse
from protos.troy.spray_robot_proxy.spray_robot_proxy_service_pb2 import IntListResponse
from protos.troy.spray_robot_proxy.spray_robot_proxy_service_pb2 import IntValueResponse
from protos.troy.spray_robot_proxy.spray_robot_proxy_service_pb2 import LineSpeedAndJointSpeedResponse
from protos.troy.spray_robot_proxy.spray_robot_proxy_service_pb2 import ResultResponse

logger = logging.getLogger(__name__)


def _robot_name(name: str) -> bytes:
    return name.encode()


class SprayRobotProxyServiceServicer(
    spray_robot_proxy_service_pb2_grpc.CarSprayRobotProxyServiceServicer,
    metaclass=GRPCServerErrorHandlerMetaClass
):
    def __init__(self):
        self.nrc = NexRobotClient()

    async def ConnectRobot(self, request, context):
        result = self.nrc.connect_robot(request.ip, request.port, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def DisconnectRobot(self, request, context):
        result = self.nrc.disconnect_robot(_robot_name(request.robot_name), request.requires_reset)
        return ResultResponse(result=result)

    async def GetConnectionState(self, request, context):
        result = self.nrc.get_connection_state(_robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def ClearError(self, request, context):
        result = self.nrc.clear_error(_robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def SetServoState(self, request, context):
        result = self.nrc.set_servo_state(request.state, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def GetServoState(self, request, context):
        value = self.nrc.get_servo_state(_robot_name(request.robot_name))
        return IntValueResponse(value=value)

    async def GetCurrentPosition(self, request, context):
        values = self.nrc.get_current_position(request.coord, _robot_name(request.robot_name))
        return DoubleListResponse(values=values)

    async def GetCurrentExtraPosition(self, request, context):
        values = self.nrc.get_current_extra_position(_robot_name(request.robot_name))
        return DoubleListResponse(values=values)

    async def SetServoPowerOn(self, request, context):
        result = self.nrc.set_servo_power_on(_robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def SetServoPowerOff(self, request, context):
        result = self.nrc.set_servo_power_off(_robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def GetRobotRunningState(self, request, context):
        value = self.nrc.get_robot_running_state(_robot_name(request.robot_name))
        return IntValueResponse(value=value)

    async def SetSpeed(self, request, context):
        result = self.nrc.set_speed(request.speed, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def GetSpeed(self, request, context):
        value = self.nrc.get_speed(_robot_name(request.robot_name))
        return IntValueResponse(value=value)

    async def SetCurrentCoord(self, request, context):
        result = self.nrc.set_current_coord(request.coord, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def GetCurrentCoord(self, request, context):
        value = self.nrc.get_current_coord(_robot_name(request.robot_name))
        return IntValueResponse(value=value)

    async def SetCurrentMode(self, request, context):
        result = self.nrc.set_current_mode(request.mode, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def GetCurrentMode(self, request, context):
        value = self.nrc.get_current_mode(_robot_name(request.robot_name))
        return IntValueResponse(value=value)

    async def SetGlobalVariant(self, request, context):
        result = self.nrc.set_global_variant(
            request.var_name.encode(),
            request.var_value,
            _robot_name(request.robot_name),
        )
        return ResultResponse(result=result)

    async def GetGlobalVariant(self, request, context):
        value = self.nrc.get_global_variant(request.var_name.encode(), _robot_name(request.robot_name))
        return DoubleValueResponse(value=value)

    async def RobotMoveJ(self, request, context):
        result = self.nrc.robot_move_j(
            list(request.pos),
            request.vel,
            request.coord,
            request.acc,
            request.dec,
            _robot_name(request.robot_name),
        )
        return ResultResponse(result=result)

    async def RobotMoveL(self, request, context):
        result = self.nrc.robot_move_l(
            list(request.pos),
            request.vel,
            request.coord,
            request.acc,
            request.dec,
            _robot_name(request.robot_name),
        )
        return ResultResponse(result=result)

    async def QueueMotionSetStatus(self, request, context):
        result = self.nrc.queue_motion_set_status(request.status, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def QueueMotionGetStatus(self, request, context):
        value = self.nrc.queue_motion_get_status(_robot_name(request.robot_name))
        return IntValueResponse(value=value)

    async def QueueMotionPushBackMoveJExtra(self, request, context):
        result = self.nrc.queue_motion_push_back_move_j_extra(
            list(request.pos),
            request.coord,
            request.vel,
            request.acc,
            request.dec,
            request.pl,
            request.tool_num,
            request.user_num,
            _robot_name(request.robot_name),
        )
        return ResultResponse(result=0 if result is None else result)

    async def QueueMotionPushBackMoveLExtra(self, request, context):
        result = self.nrc.queue_motion_push_back_move_l_extra(
            list(request.pos),
            request.coord,
            request.vel,
            request.acc,
            request.dec,
            request.pl,
            request.tool_num,
            request.user_num,
            _robot_name(request.robot_name),
        )
        return ResultResponse(result=0 if result is None else result)

    async def QueueMotionSendToController(self, request, context):
        result = self.nrc.queue_motion_send_to_controller(request.size, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def QueueMotionStop(self, request, context):
        result = self.nrc.queue_motion_stop(_robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def RobotStartJogging(self, request, context):
        result = self.nrc.robot_start_jogging(request.axis, request.direction, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def RobotStopJogging(self, request, context):
        result = self.nrc.robot_stop_jogging(request.axis, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def SetDigitalOutput(self, request, context):
        result = self.nrc.set_digital_output(request.port, request.value, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def GetDigitalOutput(self, request, context):
        values = self.nrc.get_digital_output(_robot_name(request.robot_name))
        return IntListResponse(values=values)

    async def GetDigitalInput(self, request, context):
        values = self.nrc.get_digital_input(_robot_name(request.robot_name))
        return IntListResponse(values=values)

    async def GetAnalogInput(self, request, context):
        values = self.nrc.get_analog_input(_robot_name(request.robot_name))
        return DoubleListResponse(values=values)

    async def SetAnalogOutput(self, request, context):
        result = self.nrc.set_analog_output(request.port, request.value, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def RobotExtraMoveJ(self, request, context):
        result = self.nrc.robot_extra_move_j(
            list(request.pos),
            request.vel,
            request.coord,
            request.acc,
            request.dec,
            _robot_name(request.robot_name),
        )
        return ResultResponse(result=result)

    async def RobotExtraMoveL(self, request, context):
        result = self.nrc.robot_extra_move_l(
            list(request.pos),
            request.vel,
            request.coord,
            request.acc,
            request.dec,
            _robot_name(request.robot_name),
        )
        return ResultResponse(result=result)

    async def SetToolHandNumber(self, request, context):
        result = self.nrc.set_tool_hand_number(request.tool_num, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def GetToolHandNumber(self, request, context):
        value = self.nrc.get_tool_hand_number(_robot_name(request.robot_name))
        return IntValueResponse(value=value)

    async def SetToolHandParam(self, request, context):
        result = self.nrc.set_tool_hand_param(
            request.tool_num,
            list(request.tool_param),
            _robot_name(request.robot_name),
        )
        return ResultResponse(result=result)

    async def GetToolHandParam(self, request, context):
        values = self.nrc.get_tool_hand_param(request.tool_num, _robot_name(request.robot_name))
        return DoubleListResponse(values=values)

    async def UploadJob(self, request, context):
        result = self.nrc.upload_job(request.file_path, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def JobSyncJobFile(self, request, context):
        result = self.nrc.job_sync_job_file()
        return ResultResponse(result=result)

    async def OpenJob(self, request, context):
        result = self.nrc.open_job(request.job_name, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def SetJobRunTimes(self, request, context):
        result = self.nrc.set_job_run_times(request.times, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def RunJob(self, request, context):
        result = self.nrc.run_job(request.job_name, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def StopJob(self, request, context):
        result = self.nrc.stop_job(_robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def JobGetCurrentLine(self, request, context):
        value = self.nrc.job_get_current_line(_robot_name(request.robot_name))
        return IntValueResponse(value=value)

    async def JobDelete(self, request, context):
        result = self.nrc.job_delete(request.job_name, _robot_name(request.robot_name))
        return ResultResponse(result=result)

    async def GetCurrentLineSpeedAndJointSpeed(self, request, context):
        line_speed, joint_speed, joint_speed_sync = self.nrc.get_current_line_speed_and_joint_speed(
            _robot_name(request.robot_name)
        )
        return LineSpeedAndJointSpeedResponse(
            line_speed=line_speed,
            joint_speed=joint_speed,
            joint_speed_sync=joint_speed_sync,
        )

    async def SetReceiveErrorOrWarningMessageCallback(self, request, context):
        logger.info("Remote robot error callback registration is handled by robot-proxy process")
        return ResultResponse(result=0)
