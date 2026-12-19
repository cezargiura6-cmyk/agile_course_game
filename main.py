from random import randrange
from scenes.first_scene import first_scene
from scenes.adventure_scene import adventure_scene 
from scenes.last_scene import end_scene
from utils.get_quest_goal import get_quest_goal
from player.get_player_name import get_player_name

NR_SCENES = randrange(5, 10)
PLAYER_NAME = get_player_name()
QUEST_GOAL = get_quest_goal()

def main():
   first_scene(NR_SCENES)
   for i in range(NR_SCENES):
      adventure_scene(i, NR_SCENES)
   end_scene()

if __name__ == "__main__":
   main()