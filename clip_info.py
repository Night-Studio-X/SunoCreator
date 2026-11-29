from pathlib import Path
import json



clips_json_path = Path("data/clips.json")
output_path = Path("data/clips_info.json")

def get_clips_info():
    with open(clips_json_path, "r", encoding= "utf-8") as f:
        clips = json.load(f)

    clips_info_list = []

    for clip in clips["clips"]:
        clip_id = clip["id"]
        hook = clip["hook"]
        title = clip["recommended_title"]

        clip_info = {
            "clip_id": clip_id,
            "hook": hook,
            "title": title
        }

        clips_info_list.append(clip_info)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(clips_info_list, f, ensure_ascii=False, indent=4)   

if __name__ == "__main__":
    get_clips_info()