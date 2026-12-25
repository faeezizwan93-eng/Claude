Pixel videos. Edit `vids.py`, then `python3 vo.py` (narration), `python3 mus.py` (sound), `python3 mk.py <name>` (video in `out/`). Make `s5/` and `out/` first.
`mk.py` reads the product footage as frames from `RG`: put `klip/n.json` there and extract each clip with
`ffmpeg -i klip/label.mp4 -q:v 3 <RG>/label/%04d.jpg` (same for the other clips).
