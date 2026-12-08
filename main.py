"""Astral Age Sprint entrypoint (make.fun program/v1).

The video was made before entry by make_video.py in this repository.
This program only hands in the judging sheet: it copies keyframes.jpg
(the 8-still sheet of video.mp4, made with the kit's exact ffmpeg
commands) to /output/entry.png and prints that path.
Standard library only.
"""

import os
import shutil

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
shutil.copyfile(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg"),
    out,
)
print(out)
