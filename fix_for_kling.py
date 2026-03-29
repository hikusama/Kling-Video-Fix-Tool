from moviepy import VideoFileClip
import sys

print("=== Kling Video Fix Tool (with Audio) ===\n")

# Get input file
if len(sys.argv) > 1:
    input_video = sys.argv[1]
else:
    input_video = input("Enter your video filename (e.g. myvideo.mp4): ").strip()

output_video = "fixed_for_kling.mp4"

print(f"\nProcessing: {input_video}")
print("Converting to Kling-friendly format with audio...\n")

try:
    clip = VideoFileClip(input_video)

    clip.write_videofile(
        output_video,
        codec="libx264",           # Video codec Kling likes
        audio_codec="aac",         # ← This fixes the muted audio problem
        fps=30,                    # Constant frame rate
        preset="medium",           # Good speed vs quality
        bitrate="6000k",
        threads=4,
        ffmpeg_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
        audio=True                 # Explicitly keep audio
    )

    print(f"\n✅ SUCCESS! Audio should now be preserved.")
    print(f"New file created: **{output_video}**")
    print("\nUpload this 'fixed_for_kling.mp4' to your Kling Motion Control node.")

except Exception as e:
    print(f"\n❌ Error: {e}")
    print("Tips:")
    print("- Make sure your original video has sound (test it in VLC or Windows Media Player)")
    print("- Make sure FFmpeg is installed correctly")

if 'clip' in locals():
    clip.close()