import asyncio
import nrc_interface as nrc
import logging

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 全局变量存储回调状态
callback_received = False
callback_data = None


def my_callback(message_type, message, message_code):
    """回调函数"""
    global callback_received, callback_data
    callback_received = True
    callback_data = {
        'type': message_type,
        'message': message,
        'code': message_code
    }
    logger.info(f"Received callback: Type={message_type}, Message={message}, Code={message_code}")


class AsyncNrcDemo:
    def __init__(self, ip: str, port: str):
        self.ip = ip
        self.port = port
        self.fd = None
        self.connected = False

    async def connect_and_check_state(self):
        """异步连接机器人并检查连接状态"""
        logger.info(f"Connecting to {self.ip}:{self.port}")
        
        # 在事件循环中运行同步的 nrc 函数
        loop = asyncio.get_event_loop()
        self.fd = await loop.run_in_executor(None, nrc.connect_robot, self.ip, self.port)
        logger.info(f"Connection fd: {self.fd}")
        
        # 等待连接稳定
        await asyncio.sleep(1)
        
        # 检查连接状态
        connection_state = await loop.run_in_executor(None, nrc.get_connection_status, self.fd)
        logger.info(f"Connection status: {connection_state}")
        
        if connection_state == 0:  # 假设 0 表示连接成功
            self.connected = True
            return True
        else:
            logger.error("Connection failed")
            return False

    async def set_callback(self):
        """设置回调函数"""
        if not self.connected:
            logger.error("Not connected, cannot set callback")
            return False
            
        loop = asyncio.get_event_loop()
        try:
            await loop.run_in_executor(None, nrc.set_receive_error_or_warnning_message_callback, self.fd, my_callback)
            logger.info("Successfully set callback")
            return True
        except Exception as e:
            logger.error(f"Failed to set callback: {e}")
            return False

    async def clear_error(self):
        """清除错误状态"""
        if not self.connected:
            logger.error("Not connected, cannot clear error")
            return False
            
        loop = asyncio.get_event_loop()
        try:
            await loop.run_in_executor(None, nrc.clear_error, self.fd)
            logger.info("Error cleared")
            return True
        except Exception as e:
            logger.error(f"Failed to clear error: {e}")
            return False

    async def set_robot_mode(self, mode: int):
        """设置机器人的工作模式"""
        if not self.connected:
            logger.error("Not connected, cannot set mode")
            return False
            
        loop = asyncio.get_event_loop()
        try:
            await loop.run_in_executor(None, nrc.set_current_mode, self.fd, mode)
            await asyncio.sleep(1)  # 等待模式设置完成
            
            res, current_mode = await loop.run_in_executor(None, nrc.get_current_mode, self.fd, mode)
            logger.info(f"Current mode: {current_mode}")
            return current_mode
        except Exception as e:
            logger.error(f"Failed to set mode: {e}")
            return None

    async def set_servo_state(self, state: int):
        """设置伺服状态"""
        if not self.connected:
            logger.error("Not connected, cannot set servo state")
            return False
            
        loop = asyncio.get_event_loop()
        try:
            await loop.run_in_executor(None, nrc.set_servo_state, self.fd, state)
            await asyncio.sleep(1)
            
            res, serve_state = await loop.run_in_executor(None, nrc.get_servo_state, self.fd, 0)
            if serve_state == 1:
                logger.info("Serve ready!")
            elif serve_state == 0:
                logger.info("Serve stop!")
            return serve_state
        except Exception as e:
            logger.error(f"Failed to set servo state: {e}")
            return None

    async def power_robot(self, power_on: bool):
        """控制机器人伺服电源"""
        if not self.connected:
            logger.error("Not connected, cannot control power")
            return False
            
        loop = asyncio.get_event_loop()
        try:
            if power_on:
                await loop.run_in_executor(None, nrc.set_servo_poweron, self.fd)
                logger.info("Serve power on")
            else:
                await loop.run_in_executor(None, nrc.set_servo_poweroff, self.fd)
                logger.info("Serve power off")
            return True
        except Exception as e:
            logger.error(f"Failed to control power: {e}")
            return False

    async def get_robot_position(self):
        """获取机器人当前的位置"""
        if not self.connected:
            logger.error("Not connected, cannot get position")
            return None
            
        loop = asyncio.get_event_loop()
        try:
            position = nrc.VectorDouble()
            await loop.run_in_executor(None, nrc.get_current_position, self.fd, 0, position)
            
            extra_position = nrc.VectorDouble()
            await loop.run_in_executor(None, nrc.get_current_extra_position, self.fd, extra_position)
            
            full_position = list(position)[:6] + list(extra_position)[:2]
            logger.info(f"Current position: {full_position}")
            return full_position
        except Exception as e:
            logger.error(f"Failed to get position: {e}")
            return None

    async def get_robot_running_state(self):
        """获取机器人运行状态"""
        if not self.connected:
            logger.error("Not connected, cannot get running state")
            return None
            
        loop = asyncio.get_event_loop()
        try:
            res, running_state = await loop.run_in_executor(None, nrc.get_robot_running_state, self.fd, False)
            logger.info(f"Running status: {running_state}")
            return running_state
        except Exception as e:
            logger.error(f"Failed to get running state: {e}")
            return None

    async def move_robot_to_position(self, target_pos):
        """让机器人移动到指定的位置"""
        if not self.connected:
            logger.error("Not connected, cannot move robot")
            return False
            
        loop = asyncio.get_event_loop()
        try:
            # 设置运动队列状态
            await loop.run_in_executor(None, nrc.queue_motion_set_status, self.fd, True)
            await asyncio.sleep(1)
            
            res, queue_motion_status = await loop.run_in_executor(None, nrc.queue_motion_get_status, self.fd, False)
            logger.info(f"Queue motion status: {queue_motion_status}")

            res, current_mode = await loop.run_in_executor(None, nrc.get_current_mode, self.fd, 0)
            logger.info(f"Current mode: {current_mode}")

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
            await loop.run_in_executor(None, nrc.queue_motion_push_back_moveL_extra, self.fd, cmd)
            await loop.run_in_executor(None, nrc.queue_motion_send_to_controller, self.fd, 1)
            logger.info("Send to controller")
            return True
        except Exception as e:
            logger.error(f"Failed to move robot: {e}")
            return False

    async def monitor_callback(self, duration: int = 30):
        """监控回调函数，等待指定时间"""
        global callback_received, callback_data
        logger.info(f"Monitoring callback for {duration} seconds...")
        
        start_time = asyncio.get_event_loop().time()
        while asyncio.get_event_loop().time() - start_time < duration:
            if callback_received:
                logger.info("Callback received during monitoring!")
                return callback_data
            await asyncio.sleep(0.1)
        
        logger.info("No callback received during monitoring period")
        return None

    async def run_demo(self):
        """运行完整的演示"""
        try:
            # 1. 连接机器人并检查状态
            if not await self.connect_and_check_state():
                logger.error("Failed to connect to robot")
                return

            # 2. 设置回调函数
            if not await self.set_callback():
                logger.error("Failed to set callback")
                return

            # 3. 清除错误状态
            await self.clear_error()

            # 4. 设置机器人模式 (0 - 示教模式)
            await self.set_robot_mode(0)

            # 5. 控制伺服状态
            await self.set_servo_state(0)  # 伺服停止
            await self.set_servo_state(1)  # 伺服就绪

            # 6. 伺服电源控制
            await self.power_robot(False)  # 下电
            await self.power_robot(True)   # 上电

            await asyncio.sleep(1)  # 等待一秒
            
            # 7. 获取当前位置
            await self.get_robot_position()
            
            # 8. 移动到指定位置
            pos = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 5000, 5000]
            target_pos = [pos[0], pos[1], pos[2], pos[3], pos[4], pos[5], 0, pos[6], pos[7], 0, 0, 0, 0, 0]
            await self.move_robot_to_position(target_pos)

            # 9. 监控回调函数
            logger.info("Starting callback monitoring...")
            callback_result = await self.monitor_callback(30)  # 监控30秒
            
            if callback_result:
                logger.info(f"Callback data: {callback_result}")
            else:
                logger.info("No callback received")

            # 10. 持续运行并获取状态
            logger.info("Starting continuous monitoring...")
            for i in range(10):  # 运行10次
                await self.get_robot_running_state()
                await self.get_robot_position()
                await asyncio.sleep(0.2)

        except Exception as e:
            logger.error(f"Demo failed: {e}")
        finally:
            logger.info("Demo completed")


async def main():
    """主函数"""
    # 创建异步演示实例
    demo = AsyncNrcDemo('192.168.31.95', '6001')
    
    # 运行演示
    await demo.run_demo()


if __name__ == "__main__":
    # 运行异步主函数
    asyncio.run(main())
