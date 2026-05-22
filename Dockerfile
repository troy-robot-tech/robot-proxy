# https://docs.docker.com/engine/reference/builder/
ARG BASE_IMAGE=registry.cn-hangzhou.aliyuncs.com/troy-robot/app-base:py311-2025-07-19
ARG BUILD_IMAGE=registry.cn-hangzhou.aliyuncs.com/troy-robot/build-base:py311-uv-2025-07-19
ARG ENV_IMAGE=env-image

FROM ${BUILD_IMAGE} AS uv-build
ARG PYPI_INDEX_URL=https://repo.huaweicloud.com/repository/pypi/simple
ENV VIRTUAL_ENV=/venv UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_INDEX=${PYPI_INDEX_URL}
RUN uv venv --python 3.11 /venv
COPY requirements.txt .
RUN --mount=type=ssh,uid=1000 uv pip install -r requirements.txt

FROM ${BASE_IMAGE} as env-image
COPY --from=uv-build /venv /venv
ENV PATH="/venv/bin:${PATH}"
ENV LD_LIBRARY_PATH="/venv/lib:${LD_LIBRARY_PATH}"

FROM ${ENV_IMAGE} as app-image
WORKDIR /app
ENV PYTHONPATH=/app
ENV ROBOT_IP=""

COPY . .
RUN sudo chown -R app:app /app && \
    python -m grpc_tools.protoc -I . --proto_path=protos --python_out=. --grpc_python_out=. --pyi_out=. \
    protos/troy/spray_robot_proxy/*.proto

# MUST use ENTRYPOINT in BASE_IMAGE
CMD ["bash", "scripts/start.sh"]
