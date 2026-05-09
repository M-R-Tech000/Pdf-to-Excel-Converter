import pdfplumber
import pandas as pd
import os

def extract_pdf_to_excel(pdf_path, output_excel):
    all_data = []
    
    if not os.path.exists(pdf_path):
        return

    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                table = page.extract_table()
                if table:
                    df = pd.DataFrame(table[1:], columns=table[0])
                    all_data.append(df)

        if all_data:
            final_df = pd.concat(all_data, ignore_index=True)
            final_df.to_excel(output_excel, index=False)
            
    except Exception:
        pass

if __name__ == "__main__":
    extract_pdf_to_excel("data.pdf", "extracted_data.xlsx")



