from random import randrange
from scenes.first_scene import first_scene
from scenes.adventure_scene import adventure_scene 
from scenes.last_scene import end_scene

NR_SCENES = randrange(5, 20)

def main():
   first_scene(NR_SCENES)
   for i in range(NR_SCENES):
      adventure_scene(i, NR_SCENES)
   end_scene()

if __name__ == "__main__":
   main()