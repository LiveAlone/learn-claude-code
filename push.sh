#!/bin/zsh

REMOTE_IP="${PERSONAL_VM_IP}"
REMOTE_USER="${PERSONAL_VM_USER}"
REMOTE_DIR="/home/ubuntu/src/learn-claude-code/"

echo "当前正在PUSH远程服务，目标服务器: ${REMOTE_USER}@${REMOTE_IP}, 目标目录: ${REMOTE_DIR}"

rsync -avz --exclude=".venv" --delete ./ ${REMOTE_USER}@${REMOTE_IP}:${REMOTE_DIR}

