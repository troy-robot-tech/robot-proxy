import nrc_interface as nrc
from time import sleep


def connect_and_check_state(ip: str, port: str):
    """连接机器人并检查连接状态"""
    fd = nrc.connect_robot(ip, port)
    print("fd:", fd)
    sleep(1)  # 确保连接稳定
    connection_state = nrc.get_connection_status(fd)
    print("Connection status:", connection_state)
    return fd


def set_robot_mode(mode: int, fd: int):
    """设置机器人的工作模式"""
    nrc.set_current_mode(fd, mode)
    sleep(1)  # 等待模式设置完成
    res, current_mode = nrc.get_current_mode(fd, mode)
    print("Current mode:", current_mode)
    return current_mode


def set_servo_state(state: int, fd: int):
    """设置伺服状态"""
    nrc.set_servo_state(fd, state)
    sleep(1)
    res, serve_state = nrc.get_servo_state(fd, 0)
    if serve_state == 1:
        print("Serve ready!")
    elif serve_state == 0:
        print("Serve stop!")


def power_robot(power_on: bool, fd: int):
    """控制机器人伺服电源"""
    if power_on:
        nrc.set_servo_poweron(fd)  # 打开伺服电源
        print("Serve power on")
    else:
        nrc.set_servo_poweroff(fd)  # 关闭伺服电源
        print("Serve power off")


def move_robot_to_position(target_pos, fd: int):
    """让机器人移动到指定的位置"""
    # target_pos = [pos[0], pos[1], pos[2], pos[3], pos[4], pos[5], 0, pos[6], pos[7], 0, 0, 0, 0, 0]
    nrc.queue_motion_set_status(fd, True)  # 设置运动队列状态
    sleep(1)
    res, queue_motion_status = nrc.queue_motion_get_status(fd, False)
    print("Queue motion status:", queue_motion_status)

    res, current_mode = nrc.get_current_mode(fd, 0)
    print("Current mode:", current_mode)

    cmd = nrc.MoveCmd()
    cmd.targetPosValue = nrc.VectorDouble(target_pos)
    cmd.coord = 0
    cmd.velocity = 50
    cmd.acc = 50
    cmd.dec = 50
    cmd.pl = 5
    cmd.toolNum = 0
    cmd.userNum = 0
    # 将目标位置推入队列并发送到控制器
    nrc.queue_motion_push_back_moveL_extra(fd, cmd)
    nrc.queue_motion_send_to_controller(fd, 1)
    print("Send to controller")


def get_robot_position(fd: int):
    """获取机器人当前的位置"""
    position = nrc.VectorDouble()
    nrc.get_current_position(fd, 0, position)  # 获取位置 (7 bit)
    extra_position = nrc.VectorDouble()
    nrc.get_current_extra_position(fd, extra_position)  # 获取额外位置 (5 bit)
    full_position = list(position)[:6] + list(extra_position)[:2]
    print("Current position:", full_position)
    return full_position


def get_robot_running_state(fd: int):
    """获取机器人运行状态"""
    res, running_state = nrc.get_robot_running_state(fd, False)  # 获取机器人运行状态
    print("running status:", running_state)
    return running_state


def upload_job(file_path, fd):
    """上传作业文件"""
    result = nrc.job_upload_by_file(fd, file_path)
    if result != 0:
        raise Exception(f"upload failed, error code: {result}")
    print("upload success!")


def open_job(job_name, fd):
    """打开作业文件"""
    result = nrc.job_open(fd, job_name)
    if result != 0:
        raise Exception(f"Open job failed: {job_name}, error code: {result}")
    print(f"Open job: {job_name} success!")


def set_job_run_times(times, fd):
    """设置作业文件的运行次数"""
    result = nrc.job_run_times(fd, times)
    if result != 0:
        raise Exception(f"Set job run time failed, error code: {result}")
    print(f"Set job run time {times} success!")


def run_job(job_name, fd):
    """运行作业文件"""
    result = nrc.job_run(fd, job_name)
    if result != 0:
        raise Exception(f"run job failed: {job_name}, error code: {result}")
    print(f"Run job: {job_name} success!")


def get_queue_motion_status(fd):
    res, queue_motion_status = nrc.queue_motion_get_status(fd, False)
    print("Queue motion status:", queue_motion_status)


def my_callback(message_type, message, message_code):
    print(f"Received message: Type={message_type}, Message={message}, Code={message_code}")


def set_callback(fd):
    nrc.set_receive_error_or_warnning_message_callback(fd, my_callback)
    print("Set callback success!")


def main():

    # 1. 连接机器人并检查状态
    fd = connect_and_check_state('192.168.31.95', '6001')
    set_callback(fd)

    # 2. 清除错误状态
    nrc.clear_error(fd)

    # 3. 设置机器人模式 (0 - 示教模式)
    set_robot_mode(0, fd)

    # 4. 控制伺服状态
    set_servo_state(0, fd)  # 伺服停止
    set_servo_state(1, fd)  # 伺服就绪

    # 5. 伺服电源控制
    power_robot(False, fd)  # 下电
    power_robot(True, fd)  # 上电

    sleep(1)  # 等待一秒
    get_robot_position(fd)  # 获取当前位置
    get_queue_motion_status(fd)

    pos = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 5000, 5000]
    target_pos = [pos[0], pos[1], pos[2], pos[3], pos[4], pos[5], 0, pos[6], pos[7], 0, 0, 0, 0, 0]
    move_robot_to_position(target_pos, fd)

    while True:
        sleep(1)
        print("Running...")

    # # 6. 执行测试jbr文件
    # job_name = "test"
    # # 运行模式
    # set_robot_mode(2, fd)
    # # jbr_path = os.path.join(ROOT_DIR, job_name + ".jbr")
    # upload_job('D:/car-spray-job/test.JBR', fd)
    # open_job(job_name, fd)
    # # set_job_run_times(1, fd)
    # run_job(job_name, fd)
    #
    # # 7. 持续获取当前状态和位置
    # while True:
    #     get_robot_running_state(fd)
    #     get_robot_position(fd)
    #     sleep(0.2)


if __name__ == "__main__":
    main()
