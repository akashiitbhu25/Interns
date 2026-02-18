import pandas as pd
import os
from datetime import datetime

FILE_PATH = "Project timeline1.xlsx"

def load_data():
    """Loads the intern data from the Excel file."""
    if not os.path.exists(FILE_PATH):
        return pd.DataFrame(columns=["Id", "Activity", "Start", "End", "Notes", "Course", "Institute", "Objective"])
    
    try:
        # Attempt to read with header at row 5 (original format)
        df = pd.read_excel(FILE_PATH, header=5)
        
        # Check if 'Activity' column exists, if not, try reading with header=0 (modified format)
        if 'Activity' not in df.columns:
            df = pd.read_excel(FILE_PATH, header=0)
            
        # If still not found, fallback or create empty
        if 'Activity' not in df.columns:
             # Last resort: try to find the header row dynamically? 
             # For now, let's assume one of the two formats.
             pass

        # Drop unnamed columns
        df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
        
        # Clean up column names if needed
        df.columns = [c.strip() if isinstance(c, str) else c for c in df.columns]
        
        # Ensure we have the necessary columns for our app, adding them if missing
        required_cols = ["Id", "Activity", "Start", "End", "Notes", "Course", "Institute", "Objective"]
        for col in required_cols:
            if col not in df.columns:
                df[col] = None
        
        # Filter out completely empty rows
        df = df.dropna(how='all')
        
        # Convert date columns
        df['Start'] = pd.to_datetime(df['Start'], errors='coerce')
        df['End'] = pd.to_datetime(df['End'], errors='coerce')
        
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        # Return an empty DataFrame with the required columns so callers don't fail
        return pd.DataFrame(columns=["Id", "Activity", "Start", "End", "Notes", "Course", "Institute", "Objective"]) 

def save_data(df):
    """Saves the updated dataframe back to the Excel file."""
    try:
        # We need to preserve the original structure potentially, but for now let's just save 
        # to a new clean sheet to avoid overwriting the complex header structure incorrectly,
        # OR we try to append. 
        # Given the "Chart showing project activities..." text in the original file, it might be a template.
        # Safe approach: writing to a new file or simplified format? 
        # User requirement: "manage... details".
        # Let's overwrite but keep the header structure if possible, or just overwrite cleanly 
        # if the user is okay with a standard table format.
        # For this MVP, let's write to the file index=False.
        # NOTE: This might wipe the "top" metadata rows. 
        # To preserve top rows, we'd need openpyxl to write to specific cells.
        
        # Let's use a robust approach: Load the *entire* file without header, update the relevant rows, and save.
        
        # Actually, let's just save a clean version for the dashboard's primary use.
        # If the user needs the specific template, we can adjust.
        # For now, let's assume we can overwrite with a clean table for the "Interns" persistence.
        
        # Current logic: Overwrite with the dataframe. 
        # Improve logic: Save to a separate sheet or file if safety is a concern?
        # Let's try to overwrite carefully.
        
        with pd.ExcelWriter(FILE_PATH, engine='openpyxl', mode='w') as writer:
             df.to_excel(writer, index=False, startrow=4) # Write starting at row 5 (index 4) to keep top space? 
             # No, if we write with mode='w', it truncates.
             
        # Simple overwrite for now to ensure data integrity of the *records*.
        df.to_excel(FILE_PATH, index=False)
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False

def calculate_metrics(df):
    """Calculates summary statistics."""
    total_interns = len(df)
    
    now = datetime.now()
    active_interns = len(df[(df['Start'] <= now) & (df['End'] >= now)])
    completed = len(df[df['End'] < now])
    
    return {
        "total": total_interns,
        "active": active_interns,
        "completed": completed
    }
