import sys
import os
from PIL import Image

print("Let´s get started!!!")

grabbing_folder = sys.argv[1]

created_or_used_folder = sys.argv[2]

user_name = os.getlogin()

working_directory = os.path.join(os.getcwd(), grabbing_folder)
target_folder = os.path.join(working_directory, created_or_used_folder)

print(f"Images are going to be saved to:{target_folder}")

def loop_check_convert_save(a,b):
    #loops over the folder, check if it ends with jpg converts to png and saves it
    for file in os.listdir(a):
        print("Reading file...")
        if file.endswith(".jpg"):
            print("Checking for .jpg images")
            img = Image.open(os.path.join(a, file))
            saving_dir = os.path.join(b, f"{os.path.splitext(file)[0]}.png")
            print("Saving image...")
            img.save(saving_dir, "PNG")
            print("Image saved")
        else:
            continue



if not os.path.exists(target_folder):
    os.mkdir(target_folder)

    loop_check_convert_save(working_directory,target_folder)

else:
    loop_check_convert_save(working_directory,target_folder)

print("All done!!!")



