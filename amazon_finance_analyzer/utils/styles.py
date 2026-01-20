import pandas as pd

def apply_color(val):
    """
    Maps specific status strings to background colors.
    """
    if isinstance(val, str):
        if "Green" in val:
            return 'background-color: #d4edda; color: #155724' # Light Green
        elif "Yellow" in val:
            return 'background-color: #fff3cd; color: #856404' # Light Yellow
        elif "Red" in val:
            return 'background-color: #f8d7da; color: #721c24' # Light Red
    return ''

def style_dataframe(df: pd.DataFrame):
    """
    Applies styling to the DataFrame.
    """
    # We anticipate a 'Status' column that helps determine the row color, 
    # but the user wants specific cells or rows.
    # For simplicity in this version, we will color the "Current Period Base" cell 
    # if we can mapping the status back to it, or just return the raw dataframe 
    # if we want simple Streamlit display first.
    
    # Streamlit's st.dataframe allows Pandas Styler.
    # We will assume there is a hidden 'ColorStatus' column or we just apply logic to 'Judgment'.
    
    return df.style.map(apply_color, subset=['Judgment'])
