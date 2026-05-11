# Group ZhouFenMianFan — Cross-Lingual Voice Cloning

**Technology**: Chatterbox Multilingual TTS (Week 7)  
**HPC**: 1× NVIDIA A16 (16 GB)  
**Marking alignment**: GROUP_PROJECT_GUIDE.md — Deployment 40% | Documentation 20% | Demo 25%

---

## Quick Start (3 commands)

```bash
# 1. Submit the Gradio demo job
sbatch submit_app.slurm

# 2. Wait for RUNNING status
squeue -u student23

# 3. Open SSH tunnel on your laptop, then visit http://localhost:YOUR_PORT
ssh -N -L 7860:localhost:7860 student23@aaillm.eduhk.hk
```

---

## Files

| File | Purpose |
|------|---------|
| `app.py` | Gradio demo — Clone Voice + Language Tour tabs |
| `submit_app.slurm` | Slurm job: 1× GPU, 4 h |

---

## Gradio Tab Layout

| Tab | Input | Output |
|-----|-------|--------|
| **Clone Voice** | Reference audio + text + language → | Cloned .wav playback |
| **Language Tour** | Reference audio + text → | All 7 languages generated simultaneously |
| **Settings** | — | Ethic notice, supported languages, device info |

---

## Ethical Notice

Voice cloning can be misused. For demo purposes only:
- Use voices you have explicit permission to clone
- Never use this system to impersonate real people for deception
- The Chatterbox perth watermarker patch is applied automatically

---

## Marking Checklist (GROUP_PROJECT_GUIDE.md)

- [ ] **Deployment (40%)** — TTS model loads; reference + text → cloned audio generated in < 30s
- [ ] **Documentation (20%)** — README complete; sample clips saved; ethical statement included
- [ ] **Presentation (25%)** — Live demo: clone a voice in 3+ languages during Week 12/13
- [ ] **Project Title (5%)** — Professional title on slides and Gradio header
- [ ] **Individual report (10%)** — Each member submits 1,500-word analysis via LMS
