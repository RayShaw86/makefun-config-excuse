import os, shutil
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),"02-config-excuse.txt")
def main():
    out="/output/entry.txt"
    try:
        os.makedirs("/output",exist_ok=True)
    except OSError:
        out=os.path.join("output","entry.txt"); os.makedirs("output",exist_ok=True)
    shutil.copyfile(SRC,out)
    print(out)
if __name__=="__main__":
    main()
