from random import randrange
from scenes.adventure_scene import adventure_scene 

NR_SCENES = randrange(5, 20)

def main():
   #TODO start scene
   for i in range(NR_SCENES):
      adventure_scene(i, NR_SCENES)
   #TODO end scene

if __name__ == "__main__":
   main()