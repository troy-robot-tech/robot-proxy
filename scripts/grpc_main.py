import argparse
import asyncio
import logging.config
import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from troy_common.util import file_utils

from infrastructure.adapters.grpc.grpc_server import grpc_serve
from settings import LOGGING_CONFIG

parser = argparse.ArgumentParser(prog="Car Spray Robot Proxy Server")
# store_true if flag exists, so default false
parser.add_argument("-p", "--port", default=50051, type=int, nargs="?", help="rpc server port to listen")
args = parser.parse_args()

logger = logging.getLogger(__name__)


async def start_grpc_server():
    # logging config
    logging.config.dictConfig(await file_utils.read_yaml(LOGGING_CONFIG))
    # start grpc server
    async with asyncio.TaskGroup() as tg:
        tg.create_task(grpc_serve(args.port))


if __name__ == '__main__':
    asyncio.run(start_grpc_server())
