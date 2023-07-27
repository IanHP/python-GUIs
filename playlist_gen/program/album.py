import os
import music_tag as mst

def program_album(folder_path, playlist_name, artist):

    #open up each song, and sets data
    file_list = os.listdir(folder_path) #gets a list of each file name
    
    #goes through each file, and reads in it's data to add to artist_song_dict
    for file_name in file_list:
        
        #opens up file in mst
        file_path = folder_path + "\\" + file_name 
        song_data = mst.load_file(file_path)  

        #get song's number
        split_file_name = file_name.split(" ")
        song_number = int(split_file_name[0])
        song_title = " ".join(split_file_name[1:])
        song_title = song_title.split(".")[:-1]

        #set songs number, artist, and album
        song_data["album"] = playlist_name
        song_data["artist"] = artist
        song_data["tracknumber"] = song_number
        song_data["title"] = song_title
        song_data.save()


        #set songs name
        if song_number >= 10:
            song_number_str = str(song_number)
        else:
            song_number_str = '0' + str(song_number)
        new_file_name = " ".join(split_file_name[1:])
        new_file_name = song_number_str + " " + new_file_name
        new_file_path = folder_path + "\\" + new_file_name 
        os.rename(file_path, new_file_path)



if __name__ == "__main__":
    program_album(r"C:\\Users\\sodiu\\OneDrive\\Desktop\\Bought Music\\!Playlists - Copy", "Super Awesome Test Playlist", "The Squad")

