import os 
import music_tag as mst
import random
import PIL

def program_gen(folder_path, number_type, album_type, artist_type, track_name_type, album_art_type, genre_type, file_name_type, disc_type, input_artist, input_album, input_art, input_genre):

    ##create dictionary with every song. Includes it's path, name, artist, and number
    file_list = os.listdir(folder_path) #gets a list of each file name
    artist_song_dict = {} #a dictionary with key: artist, and value: song
    
    #make sure it's only songs in file list
    for file_name in file_list:
        if file_name.split(".")[-1] == "jpg":
            file_list.remove(file_name)

    #goes through each file, and reads in it's data to add to artist_song_dict
    for file_name in file_list:
        
        #opens up file in mst
        file_path = folder_path + "\\" + file_name 

        song_data = mst.load_file(file_path)
        
        #gets the data from the song
        song_dict = {} #holds data about each song.
        artist = str(song_data["artist"])
        album = str(song_data["album"])
        song_dict["number"] = int(song_data["tracknumber"])
        song_dict["file_path"] = file_path
        song_dict["song"] = song_data

        #adds artist to dictionary if not included
        if artist not in artist_song_dict.keys():
            artist_song_dict[artist] = {"$num":0}
        if album not in artist_song_dict[artist]:
            artist_song_dict[artist][album] = []
        
        #get highest track number for artist. Saved as 0 index for each artist.
        if song_dict["number"] > artist_song_dict[artist]["$num"]:
            artist_song_dict[artist]["$num"] = song_dict["number"]

        artist_song_dict[artist][album].append(song_dict)



    #set new playlist name, + numbers for each one (attributes + name)
    
    #sorts artist list alphabetically
    artist_list = list(artist_song_dict.keys())
    artist_list.sort()
    ordered_song_list = []

    #for each artist...
    for artist in artist_list:
        album_list = list(artist_song_dict[artist].keys())[1:]
        album_list.sort()

        for album in album_list:
            song_list = artist_song_dict[artist][album] #this artist's album's song list

            for number in range(0, artist_song_dict[artist]["$num"]+1):
                for song in song_list:
                    if song["number"] == number:
                        ordered_song_list.append(song)
                    

    #if its random, randomize the list
    if number_type == "Random":
        random.shuffle(ordered_song_list)
    

    #sets new number and playlist name for each song
    for song_index, song in enumerate(ordered_song_list, 1):
        
        #edit metadata of song
        song_data = song["song"]
        
        #get path
        file_path = song["file_path"]
        file_path_list = file_path.split("\\")
        file_name = file_path_list[-1]
        file_ending = file_path_list[-1].split(".")[-1]
        
        #track number
        if number_type == "Alphabetical" or number_type == "Random":
            song_data["tracknumber"] = song_index
        elif number_type == "File Name":
            
            #see if disc number is there
            disc_number_check = file_name.split("-")
            disc_fail = False
            
            if len(disc_number_check) > 1:
                song_number = disc_number_check[1].split(" ")[0]
                disc_number = disc_number_check[0]
                if song_number.isdigit() and disc_number.isdigit():
                    song_data["discnumber"] = int(disc_number)
                    song_data["totaldiscs"] = 2  
                    song_data["tracknumber"] = int(song_number)
                else:
                    disc_fail = True
            else:
                disc_fail = True
            if disc_fail:
                split_file_name = file_name.split(" ")
                song_number = int(split_file_name[0])
                song_data["tracknumber"] = song_number
            
            song_index = int(song_number)

        #album name
        if album_type == "Input":
            song_data["album"] = input_album
        
        #artist name
        if artist_type == "Input":
            song_data["artist"] = input_artist

        #track name
        if track_name_type == "File Name":
            split_file_name = file_name.split(" ")
            song_title = " ".join(split_file_name[1:])
            song_title = song_title.split(".")[:-1]
            song_data["title"] = song_title
        
        #album art
        if album_art_type == "Jpg Path":
            input_art = input_art.replace('"', "")
            with open(input_art, 'rb') as img_in:
                song_data["artwork"] = img_in.read()
                song_data["artwork"].first.thumbnail([64, 64])
                song_data["artwork"].first.raw_thumbnail([64, 64])
        
        #genre
        if genre_type == "Input":
            song_data["genre"] = input_genre

        #disc type
        if len(disc_type) > 0:
            song_data["discnumber"] = 1
            song_data["totaldiscs"] = 1
        
        song_data.save()

        #file name
        if file_name_type == "Number + Name":
            if song_index >= 10:
                song_number_str = str(song_index)
            else:
                song_number_str = '0' + str(song_index)
            
            song_title = str(song_data["title"]).replace("<","_").replace(">","_").replace(":","_").replace("\"","_").replace("/","_").replace("\\","_").replace("|","_").replace("?","_").replace("*","_")
            
            if str(song_data["totaldiscs"]) == "1":
                file_path_list[-1] = f'{song_number_str} {song_title}.{file_ending}'
            else:
                disc_index_str = str(song_data["discnumber"])
                file_path_list[-1] = f'{disc_index_str}-{song_number_str} {song_title}.{file_ending}'
            
            new_file_path = '\\'.join(file_path_list)
            
            file_list_check = os.listdir(folder_path)
            if new_file_path not in file_list_check:
                os.rename(file_path, new_file_path)


if __name__ == "__main__":
    #program_gen(r"C:\\Users\\sodiu\\OneDrive\\Desktop\\Bought Music\\testplay - Copy", "Alphabetical", "Input", "None", "None", "None", "Number + Name", "Test Artist", "Test Album", "")
    program_gen(r"C:\Users\sodiu\OneDrive\Desktop\Bought Music\Bloc Party\Silent Alarm", "None", "None", "None", "None", "Jpg Path", "None", "None", (), "", "", r"C:\Users\sodiu\OneDrive\Desktop\Bought Music\Bloc Party\Silent Alarm\album.jpg", "")
#def program_gen(folder_path, number_type, album_type, artist_type, track_name_type, album_art_type, genre_type, file_name_type, disc_type, input_artist, input_album, input_art, input_genre):
