from pathlib import Path

def rename():

    folder = Path(r"C:\Users\FEMI\Desktop\Project Py\test_messy_folder")
    dry_run = True
    rename_count = 0
    prefix = "_clean"
    suffix = "v2"

    if not folder.exists() or not folder.is_dir():
        print("The folder is not available here")
        raise SystemExit(1)

    for item in folder.iterdir():

        if item.is_file():
            new_name= f"{prefix}{item.stem}{suffix}{item.suffix}"
            new_path = folder / new_name

            if item.name.startswith(prefix):
                continue

            if suffix and item.stem.endswith(suffix):
                continue

            if new_path.exists():
                print(f"skipping {item.name}: {new_name}")
                continue
        
            rename_count+=1

            if dry_run:
                print(f"[DRY RUN] Found: {item.name}")    

            else:
                item.rename(new_path)
                print(f"Renamed {item.name} -> {new_name}")
        
    print(f"{rename_count} file renamed succesfully")
rename()