from  pathlib import Path

def organize_folder():

    folder = Path(r"C:\Users\FEMI\Desktop\Project Py\test_messy_folder")
    dry_run = False
    moved_count = 0
    skiped_count = 0

    if not folder.exists() or not folder.is_dir():
        print("The folder is not available")
        raise SystemExit(1)

    for item in folder.iterdir():
    
        if item.is_file():
            print(item.suffix)

            if item.suffix.lower() ==".json" or item.suffix.lower() == ".csv":
                category = "Data"

            elif item.suffix.lower() == ".png" or item.suffix.lower() == ".jpg":
                category = "Images"

            elif item.suffix.lower() == ".py":
                category = "Script"

            elif item.suffix.lower() == ".txt":
                category = "Documents"

            else:
                category = "Other"

            destination = folder / category / item.name
        
            category_folder = folder / category 

            if dry_run:
                print(f" [DRY RUN] {item.name} -> {destination}")

            else:
                if destination.exists():
                    print("Folder alredy exist skip?")
                    skiped_count+=1
                    continue
                category_folder.mkdir(parents=True, exist_ok=True)

                item.rename(destination)
                moved_count+=1
                print(f" [MOVED] {item.name} -> {destination}")
                #count+=item
    print(f"{moved_count} moved succesfully")
    print(f"{skiped_count} is skipped")

organize_folder()
