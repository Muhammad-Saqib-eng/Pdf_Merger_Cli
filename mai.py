import os
from PyPDF2 import PdfMerger


def pdf_Merger(path):
    
    pdf_files=[]
    files=os.listdir(path)
    for file in files:
        name,ext=os.path.splitext(file)
        if ext.lower()==".pdf" and file!="merged.pdf":
            pdf_files.append(file)
            
    if not pdf_files:
        print("No PDF files found in the specified folder.")
        return
    
    print(f"Found {len(pdf_files)} PDF files in the specified folder.")

    for i,pdf in enumerate(pdf_files,start=1):
        print(f"{i}. {pdf}")
    
    #asking user which files to merge
    selected_files=[]
    while True:
        try:
            choice=int(input(("Enter the number of the file you want to merge (0 to finish): ")))
            if choice == 0:
                break
            elif 1 <= choice <= len(pdf_files) :
                if pdf_files[choice-1] not in selected_files:
                    selected_files.append(pdf_files[choice-1])
                    print(f"Added '{pdf_files[choice-1]}' to the merge list.")
                else:
                    print(f"'{pdf_files[choice-1]}' is already in the merge list.")
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    if not selected_files:
        print("No files selected for merging. Exiting.")
        return
    else:
        print(f"You have selected {len(selected_files)} files to merge.")

    merge_pdfs(path, selected_files) 


def merge_pdfs(path, selected_files):
    merger=PdfMerger()
    for pdf in selected_files:
        merger.append(os.path.join(path,pdf))
    merger.write(os.path.join(path,"merged.pdf"))
    merger.close()
    print("PDF files have been merged successfully into 'merged.pdf'.")
    

    


path= input("Enter the path of the folder you want to analyze: ")

if os.path.exists(path):
    pdf_Merger(path)
    
else:
    print("The specified folder path does not exist.")
    