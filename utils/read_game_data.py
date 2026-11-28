# This function is for reading data from a .txt file it assumes multiple rows which will be returned as an array
def read_game_data(file_name):
    with open(file_name, 'r') as file:
        lines = file.readlines()
        return lines