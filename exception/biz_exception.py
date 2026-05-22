import enum

from troy_common.exception import TroyException


class ErrorCode(enum.IntEnum):
    ROBOT_PROXY_ERROR = 1400001, "robot proxy sdk error"

    def __new__(cls, code: int, message: str):
        member = int.__new__(cls, code)
        member._value_ = code
        member.code = code
        member.message = message
        return member


class BizException(TroyException):

    @classmethod
    def of(cls, error_code: ErrorCode):
        return BizException(error_code.code, error_code.message)
