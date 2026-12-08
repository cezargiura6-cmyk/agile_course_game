def first_scene(NR_SCENES):
   with open("scene_data/first_scene.txt", "r") as f:
       line = f.read()
       line = line.replace("{X}", str(NR_SCENES))
       print(line)