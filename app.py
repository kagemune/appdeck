from flask import Flask, render_template
import os
import subprocess

env = os.environ.copy()
env.setdefault("DISPLAY", ":0")

APPIMAGE_PATH = "/home/yeico/AppImages/firealpaca.appimage"
COMMANDS = {
    "firealpaca": [APPIMAGE_PATH],
    "kdenlive": ["kdenlive"],
    "reaper": ["reaper"],
    "gimp": ["gimp"],
    "mute": ["pactl", "set-sink-mute", "@DEFAULT_SINK@", "toggle"],
    "steam": ["steam"],
}

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/run/<action>")
def run_action(action):
    cmd = COMMANDS.get(action)
    if not cmd:
        return ("Unknown action", 404)

    if action == "firealpaca" and not os.path.exists(APPIMAGE_PATH):
        return ("AppImage not found", 404)

    subprocess.Popen(
        cmd,
        env=env,
        start_new_session=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return ("", 204)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)