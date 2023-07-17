


def program_create_pred(data, file_path):
    """Creates the predicate file in the location

    Args:
        data (dictionary): holds widget outputs
        file_path (string): where the predicate will be placed
    """

    with open(file_path, mode="w") as file:
        
        coords = data["coords"]
        coords = coords.split(" ")

        new_coord = []
        for coord in coords:
            if coord.isdigit():
                new_coord.append(coord)
        
        
        file.write('{\n')
        file.write('  "condition": "minecraft:entity_properties",\n')
        file.write('  "entity": "this",\n')
        file.write('  "predicate": {\n')
        file.write('    "location": {\n')
        file.write('      "position": {\n')
        file.write('        "x": {\n')
        file.write(f'          "min": {new_coord[0]},\n')
        file.write(f'          "max": {new_coord[3]}\n')
        file.write('        },\n')
        file.write('        "y": {\n')
        file.write(f'          "min": {new_coord[1]},\n')
        file.write(f'          "max": {new_coord[4]}\n')
        file.write('        },\n')
        file.write('        "z": {\n')
        file.write(f'          "min": {new_coord[2]},\n')
        file.write(f'          "max": {new_coord[5]}\n')
        file.write('        }\n')
        file.write('      }\n')
        file.write('    }\n')
        file.write('  }\n')
        file.write('}\n')

if __name__ == "__main__":
    test = {}
    test["coords"] = "11 12 13 111 112 113"
    test2 = r"C:\\Users\\sodiu\\OneDrive\\Desktop\\templates\\dp_template\\data\\main\\predicates\\test.json"

    program_create_pred(test, test2)