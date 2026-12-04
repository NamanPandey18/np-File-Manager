import os
import shutil

class fileManager:
    def __init__(self):
        pass
    def file_management(self):
        while True:
            print("===========================================")
            print("             File Manager")
            print("===========================================")
            print("Enter 1 - View Files & Folders")
            print("Enter 2 - Create File ")
            print("Enter 3 - Create Folder")
            print("Enter 4 - Delete File/Folder")
            print("Enter 5 - Rename File/Folder")
            print("Enter 6 - Copy File/Folder")
            print("Enter 7 - Move File/Folder")  
            print("Enter 8 - Exit")
            print("===========================================")

            try:
                choice = int(input("Enter Number according to your work :"))
                if choice==1:
                    print ("View Files & Folders")
                    self.view_files_folders()
                elif choice==2:
                    print("Create File")
                    self.create_file()
                elif choice==3:
                    print("Create Folder")
                    self.create_folder()
                elif choice==4:
                    print("Delete File/Folder")
                    self.delete_file_folder()
                elif choice==5:
                    print("Rename File/Folder")
                    self.rename_file_folder()
                elif choice==6:
                    print("Copy File/Folder")
                    self.copy_file_folder()
                elif choice==7:
                    print("Move File/Folder")
                    self.move_file_folder()
                elif choice==8:
                    print("Exit")
                    print("THANKS FOR USING PERSONAL DEKSTOP ASSISTANT'S FILE MANAGER")
                    break
                else:
                    print("Invalid Number!!")
                    print("Try Again")

            except ValueError :
                print("Invalid Input!!")
                print("Please enter valid number")  

    def view_files_folders(self):

        path = input("Enter folder path: ").strip()
    
        if not path:
            print("Path cannot be empty!")
            print("Try Again")
            self.view_files_folders()
        try:
            if os.path.exists(path) and os.path.isdir(path):
        
                print("============ FILES & FOLDERS =============")
        
                for root, folders, files in os.walk(path):
        
                    for folder in folders:
                        print("[FOLDER]", os.path.join(root, folder))
        
                    for file in files:
                        print("[FILE]", os.path.join(root, file))
        
                print("===========================================")
        
            else:
                print("Invalid folder path!")
    
        except FileExistsError:
            print("Invalid Path")
    
                 
    def create_file(self):
        folder_path = input("Enter Folder path : ")
        if not folder_path:
            print("Folder path cann't be empty")
            print("Try Again")
            self.create_file()

        else:
            try:
                if os.path.exists(folder_path) and os.path.isdir(folder_path):
                    print("Folder exists")
                    file_name = input("Enter File name : ")

                    if not file_name:
                        print("File name cann't be empty")
                        print("Try Again")
                        self.create_file()

                    else:
                        try:
                            path = os.path.join(folder_path, file_name)
                            if os.path.exists(path):
                                print("Folder already has this file")
                            else:
                                with open(path,"w") as f :
                                    pass

                                print("File successfully created")

                        except PermissionError:
                            print("Permission denied! You cannot create a file in this folder.")

                else:
                    print("Folder not exits")
                    return
                
            except FileNotFoundError :
                print("Something Went Wrong !!!")


    def create_folder(self):
        root_path = input("Enter Root path : ")

        if not root_path:

            print("Root path cann't be empty")
            print("Try Again")
            self.create_folder()

        else:
            try:
                if os.path.exists(root_path) and os.path.isdir(root_path):

                    print("Root exists")
                    folder_name = input("Enter folder name : ")

                    if not folder_name:

                        print("Folder name cann't be empty")
                        print("Try Again")
                        self.create_folder()

                    else:
                        try:
                            path = os.path.join(root_path, folder_name)

                            if os.path.exists(path):
                                print("A file or folder with this name already esists")

                            else:
                                os.makedir(path)
                                print("Folder successfully created")

                        except PermissionError:
                            print("Permission denied! You cannot create folder.")

                else:
                    print("Root not exits")
                    return
                
            except FileNotFoundError :
                print("Something Went Wrong !!!")


    def delete_file_folder(self):
        path = input("Enter Path : ").strip()

        if not path:
            print("Path cann't be empty")
            print("Try Again")
            self.delete_file_folder()

        else:
            try:
                if os.path.exists(path) :
                    print("Path found")
                    confirm = input("Are you sure you want to delete?(y/n) : ")

                    if confirm == "y" :
                        if os.path.isfile(path):
                            os.remove(path)
                            print("A file with this name successfully deleted")

                        elif os.path.isdir(path):                             
                            shutil.rmtree(path)
                            print("A folder with this name successfully deleted")
                        
                        else:
                            print("unsupported file type")
                            return

                    else:
                        print("Deletion cancelled")
                        
                else:
                    print("A file or folder with this name not exits")
                    return 
             
            except FileNotFoundError :
                print("file or folder not found!!!")
            except PermissionError :
                print("Permission denied! You cann't delete this file or folder!!!")
            except OSError as e :
                print(f"Unable to delete : {e}")


    def rename_file_folder(self):
        old_path = input("Enter existing file/folder path: ").strip()
    
        if not old_path:
            print("Path can't be empty")
            return
    
        try:
            if not os.path.exists(old_path):
                print("File or folder does not exist")
                return
    
            new_name = input("Enter new name: ").strip()
    
            if not new_name:
                print("New name can't be empty")
                return
    
            if new_name in (".", "..") or any(char in new_name for char in '<>:"/\\|?*'):
                print("Invalid file or folder name")
                return
    
            folder_path = os.path.dirname(old_path)
            new_path = os.path.join(folder_path, new_name)
    
            if os.path.exists(new_path):
                print("A file or folder with this name already exists")
                return
    
            confirm = input("Are you sure you want to rename? (y/n): ").lower()
    
            if confirm == "y":
                os.rename(old_path, new_path)
                print("File or folder successfully renamed")
    
            else:
                print("Rename cancelled")
    
        except PermissionError:
            print("Permission denied! You cannot rename this file or folder.")
    
        except FileNotFoundError:
            print("File or folder not found")
    
        except OSError as e:
            print(f"Unable to rename: {e}")
    
        except Exception as e:
            print(f"Something went wrong: {e}")

    
    def copy_file_folder(self):
        old_path = input("Enter existing file/folder path: ").strip()
    
        if not old_path:
            print("Path can't be empty")
            return
    
        try:
            if not os.path.exists(old_path):
                print("File or folder does not exist")
                return
    
            destination = input("Enter destination folder path: ").strip()
    
            if not destination:
                print("Destination path can't be empty")
                return
    
            if not os.path.isdir(destination):
                print("Destination folder does not exist")
                return
    
            new_name = input("Enter new name: ").strip()
    
            if not new_name:
                print("New name can't be empty")
                return
    
            if new_name in (".", "..") or any(char in new_name for char in '<>:"/\\|?*'):
                print("Invalid file or folder name")
                return
    
            new_path = os.path.join(destination, new_name)
    
            if os.path.exists(new_path):
                print("File or folder already exists")
                return
    
            confirm = input("Are you sure you want to copy? (y/n): ").lower()
    
            if confirm == "y":
    
                if os.path.isfile(old_path):
                    shutil.copy2(old_path, new_path)
                    print("File successfully copied")
    
                elif os.path.isdir(old_path):
                    shutil.copytree(old_path, new_path)
                    print("Folder successfully copied")
    
                else:
                    print("Unsupported file type")
    
            else:
                print("Copy cancelled")
    
        except PermissionError:
            print("Permission denied! You cannot copy this file or folder.")
    
        except FileNotFoundError:
            print("File or folder not found")
    
        except FileExistsError:
            print("File or folder already exists")
    
        except OSError as e:
            print(f"Unable to copy: {e}")
    
        except Exception as e:
            print(f"Something went wrong: {e}")
        
    def move_file_folder(self):
        old_path = input("Enter existing file/folder path: ").strip()
    
        if not old_path:
            print("Path can't be empty")
            return
    
        try:
            if not os.path.exists(old_path):
                print("File or folder does not exist")
                return
    
            destination = input("Enter destination folder path: ").strip()
    
            if not destination:
                print("Destination path can't be empty")
                return
    
            if not os.path.isdir(destination):
                print("Destination folder does not exist")
                return
    
            new_name = input("Enter new name: ").strip()
    
            if not new_name:
                print("New name can't be empty")
                return
    
            if new_name in (".", "..") or any(char in new_name for char in '<>:"/\\|?*'):
                print("Invalid file or folder name")
                return
    
            new_path = os.path.join(destination, new_name)
            
            if os.path.isdir(old_path):
                source = os.path.abspath(old_path)
                destination_path = os.path.abspath(new_path)
            
                if os.path.commonpath([source, destination_path]) == source:
                    print("Cannot move a folder inside itself")
                    return
                
            if os.path.exists(new_path):
                print("File or folder already exists")
                return
    
            confirm = input("Are you sure you want to move? (y/n): ").lower()
    
            if confirm == "y":
                shutil.move(old_path, new_path)
                print("File or folder successfully moved")
            else:
                print("Move cancelled")
    
        except PermissionError:
            print("Permission denied! You cannot move this file or folder.")
    
        except FileNotFoundError:
            print("File or folder not found")
    
        except FileExistsError:
            print("File or folder already exists")
    
        except OSError as e:
            print(f"Unable to move: {e}")
    
        except Exception as e:
            print(f"Something went wrong: {e}")

manager = fileManager()
manager.file_management()
