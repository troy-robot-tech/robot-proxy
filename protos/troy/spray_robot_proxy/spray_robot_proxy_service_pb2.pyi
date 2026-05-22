from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class EmptyRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RobotNameRequest(_message.Message):
    __slots__ = ("robot_name",)
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    robot_name: str
    def __init__(self, robot_name: _Optional[str] = ...) -> None: ...

class ConnectRobotRequest(_message.Message):
    __slots__ = ("ip", "port", "robot_name")
    IP_FIELD_NUMBER: _ClassVar[int]
    PORT_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    ip: str
    port: str
    robot_name: str
    def __init__(self, ip: _Optional[str] = ..., port: _Optional[str] = ..., robot_name: _Optional[str] = ...) -> None: ...

class DisconnectRobotRequest(_message.Message):
    __slots__ = ("robot_name", "requires_reset")
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_RESET_FIELD_NUMBER: _ClassVar[int]
    robot_name: str
    requires_reset: bool
    def __init__(self, robot_name: _Optional[str] = ..., requires_reset: bool = ...) -> None: ...

class SetServoStateRequest(_message.Message):
    __slots__ = ("state", "robot_name")
    STATE_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    state: int
    robot_name: str
    def __init__(self, state: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class GetCurrentPositionRequest(_message.Message):
    __slots__ = ("coord", "robot_name")
    COORD_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    coord: int
    robot_name: str
    def __init__(self, coord: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class SetSpeedRequest(_message.Message):
    __slots__ = ("speed", "robot_name")
    SPEED_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    speed: int
    robot_name: str
    def __init__(self, speed: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class SetCurrentCoordRequest(_message.Message):
    __slots__ = ("coord", "robot_name")
    COORD_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    coord: int
    robot_name: str
    def __init__(self, coord: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class SetCurrentModeRequest(_message.Message):
    __slots__ = ("mode", "robot_name")
    MODE_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    mode: int
    robot_name: str
    def __init__(self, mode: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class SetGlobalVariantRequest(_message.Message):
    __slots__ = ("var_name", "var_value", "robot_name")
    VAR_NAME_FIELD_NUMBER: _ClassVar[int]
    VAR_VALUE_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    var_name: str
    var_value: float
    robot_name: str
    def __init__(self, var_name: _Optional[str] = ..., var_value: _Optional[float] = ..., robot_name: _Optional[str] = ...) -> None: ...

class GetGlobalVariantRequest(_message.Message):
    __slots__ = ("var_name", "robot_name")
    VAR_NAME_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    var_name: str
    robot_name: str
    def __init__(self, var_name: _Optional[str] = ..., robot_name: _Optional[str] = ...) -> None: ...

class MoveRequest(_message.Message):
    __slots__ = ("pos", "vel", "coord", "acc", "dec", "robot_name")
    POS_FIELD_NUMBER: _ClassVar[int]
    VEL_FIELD_NUMBER: _ClassVar[int]
    COORD_FIELD_NUMBER: _ClassVar[int]
    ACC_FIELD_NUMBER: _ClassVar[int]
    DEC_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    pos: _containers.RepeatedScalarFieldContainer[float]
    vel: int
    coord: int
    acc: int
    dec: int
    robot_name: str
    def __init__(self, pos: _Optional[_Iterable[float]] = ..., vel: _Optional[int] = ..., coord: _Optional[int] = ..., acc: _Optional[int] = ..., dec: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class QueueMotionSetStatusRequest(_message.Message):
    __slots__ = ("status", "robot_name")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    status: int
    robot_name: str
    def __init__(self, status: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class QueueMotionMoveExtraRequest(_message.Message):
    __slots__ = ("pos", "coord", "vel", "acc", "dec", "pl", "tool_num", "user_num", "robot_name")
    POS_FIELD_NUMBER: _ClassVar[int]
    COORD_FIELD_NUMBER: _ClassVar[int]
    VEL_FIELD_NUMBER: _ClassVar[int]
    ACC_FIELD_NUMBER: _ClassVar[int]
    DEC_FIELD_NUMBER: _ClassVar[int]
    PL_FIELD_NUMBER: _ClassVar[int]
    TOOL_NUM_FIELD_NUMBER: _ClassVar[int]
    USER_NUM_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    pos: _containers.RepeatedScalarFieldContainer[float]
    coord: int
    vel: float
    acc: float
    dec: float
    pl: int
    tool_num: int
    user_num: int
    robot_name: str
    def __init__(self, pos: _Optional[_Iterable[float]] = ..., coord: _Optional[int] = ..., vel: _Optional[float] = ..., acc: _Optional[float] = ..., dec: _Optional[float] = ..., pl: _Optional[int] = ..., tool_num: _Optional[int] = ..., user_num: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class QueueMotionSendRequest(_message.Message):
    __slots__ = ("size", "robot_name")
    SIZE_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    size: int
    robot_name: str
    def __init__(self, size: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class RobotStartJoggingRequest(_message.Message):
    __slots__ = ("axis", "direction", "robot_name")
    AXIS_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    axis: int
    direction: bool
    robot_name: str
    def __init__(self, axis: _Optional[int] = ..., direction: bool = ..., robot_name: _Optional[str] = ...) -> None: ...

class RobotStopJoggingRequest(_message.Message):
    __slots__ = ("axis", "robot_name")
    AXIS_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    axis: int
    robot_name: str
    def __init__(self, axis: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class SetIoRequest(_message.Message):
    __slots__ = ("port", "value", "robot_name")
    PORT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    port: int
    value: int
    robot_name: str
    def __init__(self, port: _Optional[int] = ..., value: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class SetAnalogOutputRequest(_message.Message):
    __slots__ = ("port", "value", "robot_name")
    PORT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    port: int
    value: float
    robot_name: str
    def __init__(self, port: _Optional[int] = ..., value: _Optional[float] = ..., robot_name: _Optional[str] = ...) -> None: ...

class SetToolHandNumberRequest(_message.Message):
    __slots__ = ("tool_num", "robot_name")
    TOOL_NUM_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    tool_num: int
    robot_name: str
    def __init__(self, tool_num: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class SetToolHandParamRequest(_message.Message):
    __slots__ = ("tool_num", "tool_param", "robot_name")
    TOOL_NUM_FIELD_NUMBER: _ClassVar[int]
    TOOL_PARAM_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    tool_num: int
    tool_param: _containers.RepeatedScalarFieldContainer[float]
    robot_name: str
    def __init__(self, tool_num: _Optional[int] = ..., tool_param: _Optional[_Iterable[float]] = ..., robot_name: _Optional[str] = ...) -> None: ...

class GetToolHandParamRequest(_message.Message):
    __slots__ = ("tool_num", "robot_name")
    TOOL_NUM_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    tool_num: int
    robot_name: str
    def __init__(self, tool_num: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class JobFileRequest(_message.Message):
    __slots__ = ("file_path", "robot_name")
    FILE_PATH_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    file_path: str
    robot_name: str
    def __init__(self, file_path: _Optional[str] = ..., robot_name: _Optional[str] = ...) -> None: ...

class JobNameRequest(_message.Message):
    __slots__ = ("job_name", "robot_name")
    JOB_NAME_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    job_name: str
    robot_name: str
    def __init__(self, job_name: _Optional[str] = ..., robot_name: _Optional[str] = ...) -> None: ...

class SetJobRunTimesRequest(_message.Message):
    __slots__ = ("times", "robot_name")
    TIMES_FIELD_NUMBER: _ClassVar[int]
    ROBOT_NAME_FIELD_NUMBER: _ClassVar[int]
    times: int
    robot_name: str
    def __init__(self, times: _Optional[int] = ..., robot_name: _Optional[str] = ...) -> None: ...

class ResultResponse(_message.Message):
    __slots__ = ("result",)
    RESULT_FIELD_NUMBER: _ClassVar[int]
    result: int
    def __init__(self, result: _Optional[int] = ...) -> None: ...

class IntValueResponse(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: int
    def __init__(self, value: _Optional[int] = ...) -> None: ...

class DoubleValueResponse(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: float
    def __init__(self, value: _Optional[float] = ...) -> None: ...

class IntListResponse(_message.Message):
    __slots__ = ("values",)
    VALUES_FIELD_NUMBER: _ClassVar[int]
    values: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, values: _Optional[_Iterable[int]] = ...) -> None: ...

class DoubleListResponse(_message.Message):
    __slots__ = ("values",)
    VALUES_FIELD_NUMBER: _ClassVar[int]
    values: _containers.RepeatedScalarFieldContainer[float]
    def __init__(self, values: _Optional[_Iterable[float]] = ...) -> None: ...

class LineSpeedAndJointSpeedResponse(_message.Message):
    __slots__ = ("line_speed", "joint_speed", "joint_speed_sync")
    LINE_SPEED_FIELD_NUMBER: _ClassVar[int]
    JOINT_SPEED_FIELD_NUMBER: _ClassVar[int]
    JOINT_SPEED_SYNC_FIELD_NUMBER: _ClassVar[int]
    line_speed: float
    joint_speed: _containers.RepeatedScalarFieldContainer[float]
    joint_speed_sync: _containers.RepeatedScalarFieldContainer[float]
    def __init__(self, line_speed: _Optional[float] = ..., joint_speed: _Optional[_Iterable[float]] = ..., joint_speed_sync: _Optional[_Iterable[float]] = ...) -> None: ...
