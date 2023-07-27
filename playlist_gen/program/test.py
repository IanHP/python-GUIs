import music_tag as mst

def test():
    f = mst.load_file(r"C:\\Users\\sodiu\\OneDrive\\Desktop\\Bought Music\\!Playlists\\Lena Raine - Celeste Original Soundtrack - 19 Exhale.mp3")

    #get number
    number = f['tracknumber']
    print(number)

    #set number
    f['tracknumber'] = 20

    #set album
    f['album'] = "test"

    f.save()






if __name__ == "__main__":
    test()