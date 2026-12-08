def end_scene():
    with open("scene_data/last_scene.txt", "r", encoding="utf-8") as f:
        print(f.read())