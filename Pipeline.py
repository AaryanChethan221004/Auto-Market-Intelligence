# This script runs inside a Zapier 'Code' block to sanitize RSS feed data 
# before it is sent to the LLM for analysis.

import re

# 1. GET THE DATA
# Make sure 'raw_title' is mapped to 'Title' from the RSS step
title = input_data.get('raw_title', '')

# 2. STRIP HTML TAGS (Resume Power Move)
# This regex removes anything inside < > brackets (like <b> or </b>)
clean_title = re.sub(r'<.*?>', '', title)

# 3. REMOVE RSS "NOISE"
# Removes text after a dash or pipe (e.g., " - Forbes")
clean_title = re.split(r' - | \| ', clean_title)[0].strip()

# 4. VALIDATION LOGIC
is_substantial = len(clean_title.split()) > 3

return {
    'cleaned_title': clean_title,
    'word_count': len(clean_title.split()),
    'is_substantial': is_substantial
}