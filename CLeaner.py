import os 

def createifnotexits(foldername):
    if not os.path.exists(foldername):
        os.makedirs(foldername)

        
files=os.listdir()
def move(foldername, files):
    for file in files:
        src_path=file
        dest_path=os.path.join(foldername,file)
        if os.path.isfile(src_path):
            os.replace(src_path, dest_path)
        
createifnotexits("Physics")
createifnotexits("Mechanics")
createifnotexits("Mathematics")
createifnotexits("BEE")
    

phyNotes=[]
phyfile="Physics"
phyfile=phyfile.lower()
for file in files:
    a=file.split("-")[0].lower()
    if(a==phyfile):
        phyNotes.append(file)


MechNotes=[]
Mechfile="Mechanics"
Mechfile=Mechfile.lower()
for file in files:
    a=file.split("-")[0].lower()
    if(a==Mechfile):
        MechNotes.append(file)

BEENotes=[]
BEEfile="BEE"
BEEfile=BEEfile.lower()
for file in files:
    a=file.split("-")[0].lower()
    if(a==BEEfile):
        BEENotes.append(file)


move("Physics",phyNotes)
move("Mechanics",MechNotes)
move("BEE",BEENotes)
