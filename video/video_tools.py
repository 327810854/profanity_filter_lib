from moviepy import VideoFileClip, vfx, TextClip, CompositeVideoClip

def cut_clip(input_path, output_path, start_time, end_time):
    clip = VideoFileClip(input_path).subclipped(start_time, end_time)
    clip.write_videofile(output_path)
    clip.close()

def resize_video(input_path, output_path, scale=0.5):
    clip = VideoFileClip(input_path)
    new_clip = clip.resize(scale)
    new_clip.write_videofile(output_path)
    clip.close()
    new_clip.close()

def to_grayscale(input_path, output_path):
    clip = VideoFileClip(input_path)
    gray_clip = clip.fx(vfx.blackwhite)
    gray_clip.write_videofile(output_path)
    clip.close()
    gray_clip.close()

def change_speed(input_path, output_path, factor):
    clip = VideoFileClip(input_path)
    new_clip = clip.fx(vfx.speedx, factor)
    new_clip.write_videofile(output_path)
    clip.close()
    new_clip.close()

def add_watermark(input_path, output_path, text="OSS TEAM", fontsize=30):
    clip = VideoFileClip(input_path)
    txt = TextClip(text, fontsize=fontsize, color="white").set_duration(clip.duration)
    result = CompositeVideoClip([clip, txt.set_pos(("right","bottom"))])
    result.write_videofile(output_path)
    clip.close()
    txt.close()
    result.close()
