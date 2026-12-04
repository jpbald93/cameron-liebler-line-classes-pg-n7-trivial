#!/usr/bin/env bash
cd /home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLN7
set -x
python3 reviews/run_ns.py claude-opus-4-5 reviews/promptA.md reviews/REVIEW_OPUS_A.md 3500
python3 reviews/run_ns.py claude-opus-4-5 reviews/promptB.md reviews/REVIEW_OPUS_B.md 3000
python3 reviews/run_ns.py gemini-4-neon reviews/promptA.md reviews/REVIEW_NEON_A.md 3500
python3 reviews/run_ns.py gemini-4-neon reviews/promptB.md reviews/REVIEW_NEON_B.md 3000
