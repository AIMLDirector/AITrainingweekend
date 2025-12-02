import shutil
import time
folder =  "/var/log/"
filename = "system.log"
destination = "/var/tmp/"

current_time = time.strftime("%Y%m%d%H%M%S", time.localtime()) 
zipfile = f"{filename}_{current_time}"
shutil.make_archive(zipfile, 'zip', folder, filename)
shutil.move(f"{zipfile}.zip", destination)
print(f"Backup of {filename} created at {destination}{zipfile}.zip")

