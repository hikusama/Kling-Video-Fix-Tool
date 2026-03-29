# Kling Video Fix Tool

## Setup Guide (Step-by-Step)

Follow these steps to set up the **Kling Video Fix Tool** on your computer.

### 1. Download the Tool

1. Go to the GitHub repository:
   [https://github.com/hikusama/Kling-Video-Fix-Tool](https://github.com/hikusama/Kling-Video-Fix-Tool)
2. Click the **green Code button** → Choose **Download ZIP**.
3. Extract the downloaded ZIP file to a folder on your desktop (or anywhere you like).

### 2. Install Required Software

#### Step A: Install Python

* If you don’t have Python, download it from: [https://www.python.org/downloads/](https://www.python.org/downloads/)
* **Important:** Check **“Add python.exe to PATH”** during installation.

#### Step B: Install FFmpeg (Very Important for Audio)

* Download FFmpeg from: [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)
* Windows users: Get a build from [https://www.gyan.dev/ffmpeg/builds/](https://www.gyan.dev/ffmpeg/builds/) → choose `ffmpeg-release-essentials.zip`.
* Extract it and **add the `bin` folder to your system PATH**.
* Tutorial: Search **“how to add ffmpeg to path windows”** on YouTube if needed.

#### Step C: Install the Python Package

Open Command Prompt (Windows) or Terminal (Mac/Linux) and run:

```bash
pip install moviepy
```

### 3. Run the Tool

1. Open Command Prompt / Terminal.
2. Navigate to the folder where you extracted the tool:

```bash
cd path\to\Kling-Video-Fix-Tool
```

Example (if it’s on Desktop):

```bash
cd Desktop\Kling-Video-Fix-Tool
```

3. Run the script:

* With a video file:

```bash
python kling_video_fix.py your_video.mp4
```

* Or interactive mode:

```bash
python kling_video_fix.py
```

Then type your video filename when asked.

### 4. Use the Output

After it finishes, you will get a new file:

```
fixed_for_kling.mp4
```

Upload this file to your Kling AI Motion Control node.
