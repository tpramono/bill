#%%
import pandas as pd
import webbrowser
import time
import codecs


if __name__ == '__main__':
    #%% link file
    input_web= r"HTML_LOCATION\Gmail - Your Grab E-Receipt.html"
    input_new = r"replacer.xlsx"
    output = r"HTML_LOCATION\\"
    #%%read csv
    df_replacer = pd.read_excel(input_new,dtype={'Trip':'int','Reference':'str','Output':'str'},usecols=['Trip','Reference','Output'])

    #%%               
    for trips in df_replacer['Trip'].unique():
        df_replacer_select = df_replacer[df_replacer['Trip']==trips].reset_index(drop=True)
        lines =[]
        file = codecs.open(input_web, "r", "utf-8")
        with open(input_web, mode='r') as f:
            for line in f.readlines(): # iterate thru the lines
                for i,ref in enumerate(df_replacer_select['Reference']) :
                    replacement = df_replacer_select.loc[i,'Output']
                    if ref in line: # check if is in ans in line
                        str(line)
                        line = line.replace(ref, replacement) # replace the line containing the and with the new line, you can change to what you want. 
                lines.append(line)
        html_file = output+'myfile'+str(trips)+'.html'
        with open(html_file, mode='w') as new_f:
            new_f.writelines(lines)
        print(trips)
        time.sleep(2)
        webbrowser.open_new_tab(html_file)  

# %%
