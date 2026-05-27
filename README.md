# BITS-BookofAbstract
Book of Abstract compiler for BITS conferences. 

## Requirements
An xlsx file is required containing the abstracts presented during the conference with this information: 
ID, type, session, email, title, figure, availability, authors, affiliation, motivation, methods, results, references, caption, info.

## Book compilation

### Image extraction 
Download the abstract images from the BITS server and place them in the following folders: 
- abstracts/imgs (needed to add the image inclusion line in the .tex files)  
- latex/imgs (the folder from which LaTeX will actually retrieve the images during compilation).
The image files should be named as ID.png. 

### Generation of abstracts in .tex format 
Download the Excel file containing the meeting abstracts, making sure it includes the following columns: ID, type, session, e-mail, title, availability, authors, affiliation, motivation, methods, results, references, caption, info.
Convert the downloaded .xls file to .xlsx. 
Generate the .tex files by running the Python3 script gettex.py, modifying: line 13 with the name of the .xlsx file containing the abstracts; line 121 with the image path if different from imgs.

The output will be the .tex files used to generate the abstracts in the book. 

### Required PDF files 

- Cover page (front.pdf)
- Acknowledgements (thanks.pdf)
- Sponsors (sponsors.pdf)
- Scientific Committee (committee.pdf)
- Invited Speakers (invited-speakers.pdf)
- Program (program.pdf)
- Optional final page

### Book compilation
Populate the appropriate folders with the generated files placing the .tex files and .png images into the abstracts folder. Place the PDF files into the latex directory.
Also add: the Annual Meeting logo, the BITS logo, both in PDF format. 

Modify the main.tex file accordingly:
- Annual Conference  colors
- Annual Conference logo
- Conference's sessions
- import of abstracts divided into: oral communications, flash talks, posters, young BITS, workshops and their respective sessions

### Set a password for the PDF 
pdftk BoA.pdf output book-of-abstract.pdf user_pw BITS202xCity

 
