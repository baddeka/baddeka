# How the pictures are made

Every picture on the profile is an SVG drawn by the scripts in this folder. Nothing loads from other sites.

```bash
pip install numpy pillow fonttools brotli
python art/build.py
```

- `bugs.py` draws the insects. The names, the texts and the state of every bug are in one list, `BUGS`.
- `scene.py` is the room. `pixels.py` lights it: every pixel knows which way it faces, so the laptop, the flask and the moon shine on it.
- `card.py` is the "whoami" window. Its texts are at the top of the file.
- `projects.py` has the numbers for the bar and for the poster in the room: non-empty lines of code, without libraries and built pages.
- The letters are [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) and [Tiny5](https://github.com/Gissio/font_tiny5) (SIL Open Font License, in `fonts`), the logos are from [Simple Icons](https://github.com/simple-icons/simple-icons) (CC0).
