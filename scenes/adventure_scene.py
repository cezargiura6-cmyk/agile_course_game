from utils.generate_random_monster import generate_random_monster

def adventure_scene(index, max_scenes):
    MONSTER = generate_random_monster()
    scene_text = f"Scene {index} of {max_scenes}"
    print(scene_text)