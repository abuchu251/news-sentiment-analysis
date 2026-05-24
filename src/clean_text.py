import pandas as pd
import re
def clean_text(txt):
    txt=re.sub(r'^a-zA-z\s','',txt)
    txt=re.sub(r'\s+',' ',txt)
    return txt.strip()
