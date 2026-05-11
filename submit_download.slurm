#!/bin/bash
#SBATCH --job-name=download_tts
#SBATCH --partition=gpu
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=01:00:00
#SBATCH --output=download.out

source /opt/apps/python-envs/week07/bin/activate
# Explicitly unset offline flags just in case
unset HF_HUB_OFFLINE
unset TRANSFORMERS_OFFLINE

cd ~/llm-workspace/ZFMF_code/
python download_model.py