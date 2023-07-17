


def program_create_long(data, file_path):
    """Creates the predicate file in the location

    Args:
        data (dictionary): holds widget outputs
        file_path (string): where the predicate will be placed
    """

    with open(file_path, mode="w") as file:
        
        command = data["command"]
        start_num = int(data["start_num"])
        end_num = int(data["end_num"])
        
        for num in range(start_num, end_num + 1):
            new_command = command.replace("$n$", str(num))

            file.write(f"{new_command}\n")
        
        file.write("\n\n")

if __name__ == "__main__":
    test = {}
    test["command"] = "say $n$"
    test2 = r"C:\\Users\sodiu\\OneDrive\Desktop\\templates\dp_template\data\\main\\functions\\test.mcfunction"
    test["start_num"] = 0
    test["end_num"] = 10

    program_create_long(test, test2)