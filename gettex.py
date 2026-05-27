import pylatex.utils
import pandas
import os
import re

ifile="abstracts.xlsx"

#abstracts = pandas.read_excel(ifile)
#cols = abstracts.columns
#conv = dict(zip(cols ,[str] * len(cols)))
abstracts = pandas.read_excel(ifile,sheet_name='dati')#, converters=conv)

#abstracts['title'] = abstracts['title'].astype('str')

ids = set(abstracts['ID'])
print(len(ids), ids)


abstracts = abstracts.reset_index()
abstracts = abstracts.fillna(' ')
#abstracts = abstracts[abstracts.type == "Oral communication"]


def escape_latex(s):

    s = s.replace('','')
    s = s.replace('',"'")
    s = s.replace('\_x000D\_','')
    s = s.replace('',"--")
    s = s.replace('',"---")
    s = s.replace('γ',"$\gamma$-ray")
    s = s.replace('β',"$\\beta$-")
    s = s.replace('α',"$\\alpha$-")
    s = s.replace('µ',"\\textmu ")
    s = s.replace('≈',"$\approx")
    s = s.replace('π',"$\pi$")
    s = s.replace('<', "$<$")
    s = s.replace('>', "$>$")
    s = s.replace('','``').replace('',"''")
    s = s.replace('–', '--').replace('—', '---')
    s = s.replace('','')

    return pylatex.utils.escape_latex( s.strip() )


#cartelle di destinazione secondo type
type_to_folder = {
    "Oral communication": "oral-comm",
    "Flash Talk": "flash-talk",
    "Poster": "poster",
    "Late Poster": "poster"
}

#inserisce i link in \url{}
def wrap_urls(text: str) -> str:
    return re.sub(r"https?://[^\s,;)]+", lambda m: r"\url{" + m.group(0) + "}", text)

#count = 0
for index,row in abstracts.iterrows():
    id = row['ID']
    title = escape_latex(  row['title'].strip() )
    #authors = escape_latex( row['authors'].strip() )
    authors = escape_latex(row['authors'].replace(r'\newline', '; ').strip())
    affiliations = escape_latex( row['affiliation'].strip() )
    email = escape_latex( row['email'].strip() )

    motivation = escape_latex( row['motivation'].strip() )
    methods = escape_latex( row['methods'].strip() )
    results = escape_latex( row['results'].strip() )
    caption = escape_latex( row['caption'].strip() )

    #references = escape_latex( row['references'].strip() )
    #availability = escape_latex( row['availability'].strip() )
    references = wrap_urls(escape_latex(row['references'].strip()))
    availability = wrap_urls(escape_latex(row['availability'].strip()))
    suppinfo = escape_latex( row['info'].strip() )

#determina la cartella giusta
    atype = row['type']
    folder = type_to_folder.get(atype, "Other")

    print(f"- {atype} {id} → {folder}")

    #path del file di output
    tex_path = os.path.join(folder, f"{id}.tex")

    
    with open(tex_path, "w", encoding="utf-8") as ofile:

        ofile.write("\\begin{center}\n")
        ofile.write("\\section*{\n")
        ofile.write("{\\Large \\noindent \\bf\n")
        ofile.write("{"+ title +"}\n")
        ofile.write("}}\n")
        ofile.write("\\addcontentsline{toc}{section}{{\n")
        ofile.write(title+"\n")
        ofile.write("}}\n")
        ofile.write("\\end{center}\n")
        ofile.write("\\begin{center}\n")
        ofile.write(authors+"\n")
        ofile.write("\\end{center}\n")
        ofile.write("{\\footnotesize\n")
        ofile.write(affiliations+"\n")
        ofile.write("}\\\\\n\n")
        ofile.write("{\\small\n")
        ofile.write("\\noindent\n")
        ofile.write("Correspondence: "+email+"\n")
        ofile.write("}\n")
        ofile.write("\\\\\\\\\n")
        ofile.write("\n")
        ofile.write("\\noindent\n")
        ofile.write("{\\bf Motivation.} \n")
        ofile.write(motivation+"\n")
        ofile.write("\\\\\\\\{\\bf Methods.}\n")
        ofile.write(methods+"\n")
        ofile.write("\\\\\\\\{\\bf Results.}\n")
        ofile.write(results+"\n")
        ofile.write("\\\\\n\n")


        img_path = os.path.join("imgs", f"{id}.png")

        if os.path.exists(img_path):
            ofile.write("\\begin{center}\n")
            ofile.write("\\includegraphics[width=0.8\\textwidth]{" + img_path.replace("\\","/")+"}\n")
            ofile.write("\\end{center}\n")
            #ofile.write("\\noindent\n")
            #ofile.write("\\\\\n\n")

        if len(caption) > 0:
            ofile.write("\\noindent\n")
            #ofile.write("{\\bf }\\\\\n")
            ofile.write(caption+"\n")
            ofile.write("\\\\\n\n")

        if len(references) > 0:
            ofile.write("\\noindent\n")
            ofile.write("{\\bf References}\\\\\n")
            ofile.write(references+"\n")
            ofile.write("\\\\\n\n")

        if len(availability) > 0:
            ofile.write("\\noindent\n")
            ofile.write("{\\bf Availability}\\\\\n")
            ofile.write(availability+"\n")
            ofile.write("\\\\\n\n")

        if len(suppinfo) > 0:
            ofile.write("\\noindent\n")
            ofile.write("{\\bf Supplementary information}\\\\\n")
            ofile.write(suppinfo+"\n")
            ofile.write("\\\\\n\n")

        ofile.write("\\newpage\n")

        ofile.flush()
        ofile.close()
