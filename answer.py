def fileReader():
    filename = input("Enter the filename to read: ")
    
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
            modified = content.upper()
            
            newFile = "new_" + filename
            with open(newFile, "w", encoding="utf-8") as modifiedFile:
                modifiedFile.write(modified)

            print(f"File modified successfully and saved as: {newFile}")
    except FileNotFoundError:
        print("File not found.")
    except PermissionError:
        print("Permission denied.")
    except Exception as e:
        print(f"Unexpected error!! {e}")
fileReader()
