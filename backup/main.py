import os
import shutil
from datetime import date

def start():
    
    #create backup folder
    today = date.today()
    file_dest_name = f"{today} Backup"
    file_dest = r"F:\\" + file_dest_name
    if not os.path.exists(file_dest):
        os.mkdir(file_dest)
    
    if not os.path.exists("F:"):
        raise Exception("Backup not plugged in")

    print("Backup folder created...")

    ##SSD
    #import minecraft
    #shutil.copytree(src=r"C:\\Users\\sodiu\\AppData\\Roaming\\.minecraft\\saves", dst=f"{file_dest}\\.minecraft")
    print(".minecraft copied...")

    #import desktop
    #shutil.copytree(src=r"C:\\Users\\sodiu\\OneDrive\\Desktop", dst=f"{file_dest}\\Desktop")
    print("desktop copied...")

    #import docs
    #shutil.copytree(src=r"C:\\Users\\sodiu\\OneDrive\\Documents", dst=f"{file_dest}\\Documents")
    print("documents copied...")
    
    
    ##HARDRIVE
    #minecraft archives
    shutil.copytree(src=r"D:\\Minecraft Archives\\maps\\20_7_bomb buddies v1.1\\bomb buddies v1.1", dst=f"{file_dest}\\Minecraft Archives")
    print("minecraft archives copied...")
    
    #media
    shutil.copytree(src=r"D:\\Media", dst=f"{file_dest}\\Media")
    print("media copied...")
    
    #school
    shutil.copytree(src=r"D:\\School", dst=f"{file_dest}\\archives\\School")
    print("school archive copied...")

    #coding archive
    shutil.copytree(src=r"D:\\Coding Archive", dst=f"{file_dest}\\archives\\Coding Archive")
    print("coding archive copied...")

    #game saves
    shutil.copytree(src=r"D:\\Game Saves", dst=f"{file_dest}\\archives\\Game Saves")
    print("game save archive copied...")

    #misc
    shutil.copytree(src=r"D:\\Misc", dst=f"{file_dest}\\archives\\Misc")
    print("misc archive copied... done!")




if __name__ == "__main__":
    start()