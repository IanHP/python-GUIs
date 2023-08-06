import os 
import music_tag as mst


def program_genalph(folder_path, album_type, artist_type, track_name_type, file_name_type, input_artist, input_album):

    ##create dictionary with every song. Includes it's path, name, artist, and number
    file_list = os.listdir(folder_path) #gets a list of each file name
    artist_song_dict = {} #a dictionary with key: artist, and value: song
    
    #goes through each file, and reads in it's data to add to artist_song_dict
    for file_name in file_list:
        
        #opens up file in mst
        file_path = folder_path + "\\" + file_name 
        song_data = mst.load_file(file_path)
        
        #gets the data from the song
        song_dict = {} #holds data about each song.
        artist = str(song_data["artist"])
        song_dict["number"] = int(song_data["tracknumber"])
        song_dict["file_path"] = file_path
        song_dict["song"] = song_data

        #adds artist to dictionary if not included
        if artist not in artist_song_dict.keys():
            artist_song_dict[artist] = [0]
        
        #get highest track number for artist. Saved as 0 index for each artist.
        if song_dict["number"] > artist_song_dict[artist][0]:
            artist_song_dict[artist][0] = song_dict["number"]

        artist_song_dict[artist].append(song_dict)


    #set new playlist name, + numbers for each one (attributes + name)
    song_index = 0 #each songs album number
    
    #sorts artist list alphabetically
    artist_list = list(artist_song_dict.keys())
    artist_list.sort()

    #for each artist...
    for artist in artist_list:
        song_list = artist_song_dict[artist] #this artist's song list

        #create a list that is in order of song number
        ordered_song_list = []
        for number in range(0, song_list[0]+1):
            for song in song_list[1:]:
                if song["number"] == number:
                    ordered_song_list.append(song)
                    
        
        #sets new number and playlist name for each song
        for song in ordered_song_list:
            
            #edit metadata of song
            song_data = song["song"]
            
            file_path = song["file_path"]
            file_path_list = file_path.split("\\")
            file_name = file_path_list[-1]
            file_ending = file_path_list[-1].split(".")[-1]

            #track number
            song_index += 1
            song_data["tracknumber"] = song_index
            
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
            
            song_data.save()

            #file name
            if file_name_type == "Number + Name":
                if song_index >= 10:
                    song_number_str = str(song_index)
                else:
                    song_number_str = '0' + str(song_index)
                
                song_title = str(song_data["title"]).replace("<","_").replace(">","_").replace(":","_").replace("\"","_").replace("/","_").replace("\\","_").replace("|","_").replace("?","_").replace("*","_")
                file_path_list[-1] = f'{song_number_str} {song_title}.{file_ending}'
                new_file_path = '\\'.join(file_path_list)
                os.rename(file_path, new_file_path)


if __name__ == "__main__":
    program_genalph(r"C:\\Users\\sodiu\\OneDrive\\Desktop\\Bought Music\\!Playlists - Copy", "Input", "Input", "File Name", "Number + Name", "Test Artist", "Test Album")