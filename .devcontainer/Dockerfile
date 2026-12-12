FROM python:3.12

ARG USERNAME=iotk_worker
ARG USER_UID=1111
ENV USER_GID=${USER_UID}
ENV USER_HOME=/home/${USERNAME}

RUN groupadd --gid ${USER_GID} ${USERNAME}
RUN useradd --uid ${USER_UID} --gid ${USER_GID} -s /bin/bash -m ${USERNAME}

USER ${USERNAME}
WORKDIR ${USER_HOME}

ENV PY_VENV_DIR="${USER_HOME}/py_venv"
RUN python3 -m venv "$PY_VENV_DIR"

ENV PATH="${PY_VENV_DIR}/bin:${USER_HOME}/.local/bin:$PATH"

COPY . ./workspace
WORKDIR ${USER_HOME}/workspace

ENTRYPOINT [ "/bin/bash" ]