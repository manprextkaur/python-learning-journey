folder={
    "notes.txt":None,
    "photos":{"a.jpg": None,"b.jpg":None},
    "projects":{"app.py":None,"data":{"marks.csv":None}},
}
def count_files(folder):
    total=0
    for name, value in  folder.items():
        if value is None:
            total+=1
        else:
            total+=count_files(value)
    return total
print("total files",count_files(folder))