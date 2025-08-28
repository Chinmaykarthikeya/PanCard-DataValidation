import pandas as pd 
import regex as re
df = pd.read_excel('PAN Number Validation Dataset.xlsx')

print('Total records = ',len(df))
total_records = len(df)

# Data Cleaning
df["Pan_Numbers"] = df['Pan_Numbers'].astype('string').str.strip().str.upper()



df = df.replace({"Pan_Numbers":''}, pd.NA).dropna(subset="Pan_Numbers")


print('Total records = ',len(df))

print('Unique values = ', df["Pan_Numbers"].nunique())

df = df.drop_duplicates(subset="Pan_Numbers", keep='first')
print('Total records = ',len(df))


# Validation

def has_adjacent_repitition(pan): 
    return any(pan[i] == pan[i+1] for i in range(len(pan)-1))


def is_sequencial(pan):
    return all(ord(pan[i+1]) - ord(pan[i]) == 1 for i in range(len(pan)-1))



def is_valid_pan(pan):
    if len(pan) != 10:
        return False 
    
    if not re.match(r'^[A-Z]{5}[0-9]{4}[A-Z]$', pan):
        return False 
    
    if has_adjacent_repitition(pan):
        return False 
    
    if is_sequencial(pan):
        return False
    
    return True

df["Status"] = df["Pan_Numbers"].apply(lambda x: "Valid" if is_valid_pan(x) else "Invalid")
print(df.head(10))

valid_cnt = (df["Status"]=='Valid').sum()
invalid_cnt = (df["Status"]=='Invalid').sum()
missing_cnt = total_records - (valid_cnt+invalid_cnt)

print('Total records = ', total_records)
print('Valid = ', valid_cnt)
print('Invalid = ', invalid_cnt)
print('Missing = ', missing_cnt)

df_summary = pd.DataFrame({ "TOTAL PROCESSED RECORDS":[total_records]
                           ,"TOTAL VALID COUNT": [valid_cnt]
                           ,"TOTAL INVALID COUNT": [invalid_cnt]
                           ,"TOTAL MISSING PANS": [missing_cnt]})
print(df_summary.head())

with pd.ExcelWriter("PAN VALIDATION RESULT.xlsx") as writer:
    df.to_excel(writer, sheet_name="PAN Validations",index=False)
    df_summary.to_excel(writer, sheet_name="SUMMARY",index=False)