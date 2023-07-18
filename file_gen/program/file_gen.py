

def program_file_gen(folder_path, file_data, start_num, end_num):

    for num in range(start_num, end_num+1):
        
        file_path = folder_path + str(num) + ".mcfunction"
        with open(file_path, mode="w") as file:
            
            file_data = file_data.replace("$n$", str(num))
            file.write(file_data)
