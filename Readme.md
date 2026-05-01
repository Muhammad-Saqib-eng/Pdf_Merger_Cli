PDF Merger CLI
A command-line tool built with Python that lets you select and merge multiple PDF files from a folder into a single output file. No GUI, no extra setup — just run it from the terminal and it handles everything interactively.


What It Does
You give it a folder path. It scans that folder, finds all the PDF files inside, and shows them to you as a numbered list. Then it asks you which ones you want to merge and in what order. Once you are done selecting, it merges them into a single file called merged.pdf saved in the same folder.

How It Works (Step by Step)

    1. The program asks you to enter a folder path.
    2. It checks if that path actually exists using os.path.exists.
    3. If the path is valid, it scans all files in that folder using os.listdir.
    4. For each file, it splits the name and extension using os.path.splitext and keeps only the .pdf files. It also skips any existing merged.pdf so you do not accidentally merge a previously merged file.
    5. It prints the found PDF files as a numbered list using enumerate.
    6. You type the number of each file you want to include in the merge, one at a time. Type 0 when you are done selecting.
    7. Duplicate selections are handled — if you enter the same number twice, the file is not added again.
    8. If you enter something that is not a number, the program catches it using a ValueError and asks you to try again.
    9. Once you confirm your selection, PyPDF2.PdfMerger appends each selected PDF in order and writes the final output to merged.pdf in the same folder.

Project Structure
Pdf_Merger_Cli/
└── pdf_merger.py

Requirements
Python 3.x
PyPDF2

Install the dependency with:
pip install PyPDF2

How to Run
python pdf_merger.py

Then follow the prompts in the terminal.

Example session:
    Enter the path of the folder you want to analyze: C:\Users\Saqib\Documents\PDFs

    Found 3 PDF files in the specified folder.
    1. assignment1.pdf
    2. notes.pdf
    3. slides.pdf

    Enter the number of the file you want to merge (0 to finish): 1
    Added 'assignment1.pdf' to the merge list.

    Enter the number of the file you want to merge (0 to finish): 3
    Added 'slides.pdf' to the merge list.

    Enter the number of the file you want to merge (0 to finish): 0

    You have selected 2 files to merge.
    PDF files have been merged successfully into 'merged.pdf'.


Built With
os — for reading the folder and checking if the path exists
PyPDF2 — for appending and writing the merged PDF
No argparse needed here since the tool runs interactively through input()

Author
Muhammad Saqib — BS Software Engineering, Air University Islamabad