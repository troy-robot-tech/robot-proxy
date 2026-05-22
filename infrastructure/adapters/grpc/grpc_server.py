import asyncio
import logging.config

import grpc
from grpc.aio import Server
from troy_common.grpc import GrpcChannelWrapper
from troy_common.grpc import GRPCConfiger

from infrastructure.adapters.grpc.server import SprayRobotProxyServiceServicer
from protos.troy.spray_robot_proxy import spray_robot_proxy_service_pb2_grpc

logger = logging.getLogger(__name__)

DEFAULT_RPC_PORT = 50051

# Coroutines to be invoked when the event loop is shutting down.
_cleanup_coroutines = []


async def grpc_serve(server_port: int):
    options = GRPCConfiger.server_configer().options()

    aio_server = grpc.aio.server(options=options)

    spray_robot_proxy_service_pb2_grpc.add_CarSprayRobotProxyServiceServicer_to_server(
        SprayRobotProxyServiceServicer(),
        aio_server,
    )

    try:
        await __do_serve(server_port, aio_server)
    except asyncio.CancelledError:
        await grpc_shutdown()


async def __do_serve(server_port, aio_server: Server):
    aio_server.add_insecure_port(f"[::]:{server_port}")

    await aio_server.start()
    logger.info('grpc server started at %d', server_port)

    async def server_graceful_shutdown():
        logging.info("start grpc graceful shutdown ...")

        await GrpcChannelWrapper.close_channels()
        # Shuts down the server with 5 seconds of grace period. During the
        # grace period, the server won't accept new connections and allow
        # existing RPCs to continue within the grace period.
        await aio_server.stop(5)

    _cleanup_coroutines.append(server_graceful_shutdown())
    await aio_server.wait_for_termination()


async def grpc_shutdown():
    for coro in _cleanup_coroutines:
        await coro
