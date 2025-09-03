import os
import shutil
from pathlib import Path
import re
from pprint import pprint

os.chdir("C:/Users/geral/Downloads")
path = os.getcwd()

categories = ['Documents', 'Images', 'Videos', 'Archives']
extentions = []
filered_exten = {}


def create_file(direc):
    for i in direc:
        os.makedirs(f'{i}', exist_ok = True)

def list_filter_directories(direc, exten=''):
    num = 0
    listing = []
    for i in os.listdir(direc):
        if i.endswith(exten) == True:
            num += 1
            listing.append(i)
            filered_exten[exten] = {"listing"  : [i for i in listing], 'total': num}


def list_extension(direc):
    pattern = r'\.\w+$'

    for i in os.listdir(direc):
        exs = re.findall(pattern, i)
        for i in exs:
            if i not in extentions:
                extentions.append(i)
            else:
                pass

def sorter(files):
    documents_ext= ['.docx', '.pdf', '.xlsx', '.pptx', '.csv', '.js']
    images_ext = ['.jpeg', '.png', 'jpg']
    archives_ext = ['.msi', '.exe', '.ics', '.zip']

    for file, docs in files.items():
        for item_name in docs['listing']:
            # print(item_name)
            item_path = os.path.join(path, item_name)

            if os.path.isdir(item_path):
                continue  # Skip directories

            if os.path.abspath(item_path) == os.path.abspath(path):
                continue

            # Determine destination folder
            if any(item_name.endswith(ext) for ext in documents_ext):
                dest_dir = os.path.join(path, "Documents")
            elif any(item_name.endswith(ext) for ext in images_ext):
                dest_dir = os.path.join(path, "Images")
            elif any(item_name.endswith(ext) for ext in archives_ext):
                dest_dir = os.path.join(path, "Archives")
            else:
                continue  # Skip if no match

            os.makedirs(dest_dir, exist_ok=True)

            # Avoid moving into itself
            try:
                shutil.move(item_path, dest_dir)
                print(f"Moved: {item_name} → {dest_dir}")
            except PermissionError:
                print(f"Permission denied: {item_name}")
            except shutil.Error as e:
                print(f"Move error: {e}")

            # for dox in documents_ext:
            #     if item_name.endswith(dox):
            #         doc_dir = os.path.join(path, "Documents")
            #         if path != doc_dir:
            #             shutil.move(path, doc_dir)
            # for ima in images_ext:
            #     dest_dir = os.path.join(path, "Images")
            #     if item_name.endswith(ima):
            #         if path != dest_dir:
            #             shutil.move(path, dest_dir)
            # for arc in archives_ext:
            #     arc_dir = os.path.join(path, "Archives")
            #     if item_name.endswith(arc):
            #         if path != arc:
            #             shutil.move(path, arc_dir)


# Sort By Size
def size_Sort(direc, categories):
    for category in categories:
        print("\n📁 Category:", category)
        cat_path = os.path.join(direc, category)

        if not os.path.isdir(cat_path):
            print(f"⚠️ Skipping: {cat_path} is not a valid directory.")
            continue

        file_sizes = []
        for filename in os.listdir(cat_path):
            file_path = os.path.join(cat_path, filename)
            if os.path.isfile(file_path):
                stats = os.stat(file_path)
                file_sizes.append((filename, stats.st_size))

        # Sort by size descending
        sorted_files = sorted(file_sizes, key=lambda x: x[1], reverse=True)

        # Pretty print results
        pprint(sorted_files)




if __name__ == '__main__':
    # create_file(categories)
    list_extension(path)
    for x in extentions:
        list_filter_directories(path, x)

    sorter(filered_exten)
    size_Sort(path, categories)
