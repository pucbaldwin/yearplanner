import calendar
from datetime import date
import html
import textwrap

def generate_designer_planner():
    # --- 1. DATA ---
    birthdays = {
        (1, 27): "Phil", (1, 31): "Liam", (2, 16): "Nanna", (2, 21): "Kat",
        (4, 9): "Nicky", (5, 14): "Amara", (5, 27): "Maya", (6, 5): "Nick",
        (8, 13): "Peter", (8, 20): "Mormor", (8, 30): "Henrik", (9, 20): "Marianne",
        (10, 6): "Mikael", (11, 1): "Linus", (11, 19): "Grandad"
    }

    events = {
        (1, 5): "Spring Term Starts", (3, 27): "Spring Term Ends",
        (4, 13): "Summer Term Starts", (7, 17): "Summer Term Ends",
        (9, 1): "INSET Day", (9, 2): "Term Starts (Y7/12)",
        (9, 3): "Term Starts (All)", (10, 21): "Autumn Term Ends",
        (10, 22): "Wellbeing Day", (10, 23): "Wellbeing Day",
        (11, 2): "Term 2 Starts", (12, 18): "Term Ends"
    }

    # Expanded Quote List (50+ items for unique weekly quotes)
    quotes_pool = [
        "As You Wish.", "Inconceivable!", "Life moves pretty fast.", 
        "Bueller? Bueller?", "Don't you forget about me.", "Make a wish.",
        "Have fun storming the castle!", "We're all pretty bizarre.", 
        "You're not dying.", "Mawage.", "Twue Wuv.", "Drop. Your. Sword.",
        "Anyone? Anyone?", "Screws fall out all the time.", "Pardon my French.",
        "I'm not a witch, I'm your wife!", "He's only mostly dead.", 
        "Demented and sad, but social.", "Could you describe the ruckus?",
        "Only the meek get pinched.", "Prepare to die.", "Get the paddy wagon.",
        "Chicks cannot hold their smoke.", "Neo-Maxi-Zoom-Dweebie.",
        "What's happening hot stuff?", "Married to the music.", "True Love.",
        "My name is Inigo Montoya.", "Stop that rhyming!", "Anybody want a peanut?",
        "Death cannot stop true love.", "Life is pain, Highness.", "I am not left-handed.",
        "Rodents of Unusual Size.", "Not to 50!", "Offer me money.",
        "You killed my father.", "Where is the poison?", "Nine times.",
        "Save Ferris.", "You're still here?", "It's over. Go home.",
        "Eat my shorts.", "Mess with the bull...", "...you get the horns.",
        "Wax on, wax off.", "Nobody puts Baby in a corner.", "Great Scott!", 
        "Where we're going...", "...we don't need roads.", "I feel the need...", 
        "...for speed.", "E.T. phone home.", "Be excellent to each other."
    ]

    closed_periods = [
        (date(2026, 2, 16), date(2026, 2, 20), "Half Term"),
        (date(2026, 3, 30), date(2026, 4, 10), "Easter Break"),
        (date(2026, 5, 25), date(2026, 5, 29), "Half Term"),
        (date(2026, 7, 20), date(2026, 9, 1), "Summer Hols"),
        (date(2026, 10, 22), date(2026, 10, 23), "Wellbeing"),
        (date(2026, 10, 26), date(2026, 10, 30), "Half Term"),
        (date(2026, 12, 21), date(2026, 12, 31), "Xmas Break")
    ]

    bank_holidays = {
        (1, 1): "New Year's Day", (4, 3): "Good Friday", (4, 6): "Easter Monday",
        (5, 4): "Early May BH", (5, 25): "Spring BH", (8, 31): "Summer BH",
        (12, 25): "Christmas Day", (12, 28): "Boxing Day (Sub)"
    }

    # --- 2. LOGIC: ALLOCATE QUOTES ---
    # Goal: 1 quote per week, preferably Sunday. If birthday on Sunday, move it.
    daily_quotes = {}
    
    # Get all Sundays
    sundays = []
    d = date(2026, 1, 1)
    while d.year == 2026:
        if d.weekday() == 6: # Sunday
            sundays.append(d)
        d = d.replace(day=d.day + 1) if d.day < calendar.monthrange(d.year, d.month)[1] else date(d.year + (d.month//12), (d.month%12)+1, 1)

    import random
    
    for i, sunday_date in enumerate(sundays):
        q_text = quotes_pool[i % len(quotes_pool)]
        
        target_date = sunday_date
        
        # Check collision with birthdays
        found_slot = False
        candidates = [0, -1, -2, 1, 2] # offsets from Sunday
        
        for offset in candidates:
            from datetime import timedelta
            check_date = sunday_date + timedelta(days=offset)
            
            if check_date.year != 2026: continue
            
            # Is there a birthday?
            if (check_date.month, check_date.day) not in birthdays:
                daily_quotes[(check_date.month, check_date.day)] = q_text
                found_slot = True
                break
        
        if not found_slot:
            # Fallback
            daily_quotes[(sunday_date.month, sunday_date.day)] = q_text


    # --- 3. CONFIGURATION & STYLING ---
    PALETTE = {
        "bg": "#fdfbf7",
        "text_dark": "#2c3e50",
        "text_quote": "#7f8c8d",
        "accent_pink": "#e5989b", 
        "accent_term": "#b5e48c", 
        "accent_hol": "#ffe5b4",
        "grid_line": "#e0e0e0",
        "month_headers": [
            "#ffb5a7", "#fcd5ce", "#f8edeb", "#f9dcc4", "#fec89a", "#e8e8e4",
            "#d8e2dc", "#ece4db", "#ffe5d9", "#ffd7ba", "#fec5bb", "#fae1dd"
        ]
    }
    
    # Inline Styles for Vector Editors (Affinity/Illustrator compatibility)
    STYLE_ATTRS = {
        "title": f'font-family="\'Playfair Display\', serif" font-weight="700" fill="{PALETTE["text_dark"]}"',
        "subtitle": f'font-family="\'Playfair Display\', serif" font-weight="400" font-style="italic" fill="{PALETTE["accent_pink"]}"',
        "month_label": f'font-family="\'Lato\', sans-serif" font-weight="700" letter-spacing="2" fill="{PALETTE["text_dark"]}"',
        "day_num": f'font-family="\'Lato\', sans-serif" font-weight="700" fill="{PALETTE["text_dark"]}"',
        "day_name": f'font-family="\'Lato\', sans-serif" font-weight="300" fill="#666" font-size="8px" text-transform="uppercase"',
        "event_birthday": f'font-family="\'Lato\', sans-serif" font-weight="700" fill="{PALETTE["accent_pink"]}" font-size="9px"',
        "event_term": f'font-family="\'Lato\', sans-serif" font-weight="400" fill="#555" font-size="8px"',
        "quote": f'font-family="\'Courier Prime\', monospace" fill="{PALETTE["text_quote"]}" font-size="9px"',
        "footer": f'font-family="\'Caveat\', cursive" fill="{PALETTE["text_dark"]}"'
    }

    # A2 Aspect Ratio (1 : 1.414)
    # 1450 width -> ~2050 height
    width, height = 1450, 2050
    col_width, row_height = 110, 50
    start_x, start_y = 60, 250 # Moved grid down to accommodate lower title

    svg = []
    # Adding width/height explicitly for Affinity/Illustrator
    svg.append(f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">')
    
    # Embed Fonts (for browsers)
    svg.append(f'''
    <defs>
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Caveat:wght@400;700&amp;family=Courier+Prime:wght@400&amp;family=Lato:wght@300;400;700&amp;family=Playfair+Display:ital,wght@0,400;0,700;1,400&amp;display=swap');
        </style>
    </defs>
    ''')
    
    # Background
    svg.append(f'<rect width="100%" height="100%" fill="{PALETTE["bg"]}" />')
    
    # Title (Moved Down)
    title_text = "Because Life Moves Pretty Fast"
    svg.append(f'<text x="{width/2}" y="120" {STYLE_ATTRS["title"]} font-size="80" text-anchor="middle">2026</text>')
    svg.append(f'<text x="{width/2}" y="170" {STYLE_ATTRS["subtitle"]} font-size="28" text-anchor="middle">"{html.escape(title_text)}"</text>')

    months = ["JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"]

    # Month Headers & Separators
    grid_bottom_y = start_y + 45 + (31 * row_height)
    
    for i, month_name in enumerate(months):
        x = start_x + (i * col_width)
        # GAP INCREASE: width is now col_width - 12
        svg.append(f'<rect x="{x}" y="{start_y}" width="{col_width-12}" height="40" rx="4" fill="{PALETTE["month_headers"][i]}" />')
        svg.append(f'<text x="{x + (col_width-12)/2}" y="{start_y + 26}" {STYLE_ATTRS["month_label"]} font-size="12" text-anchor="middle">{month_name[:3]}</text>')
        
        # REMOVED VERTICAL SEPARATORS HERE

    # Grid
    for day in range(1, 33):
        y = start_y + 45 + ((day - 1) * row_height)
        
        for m_idx in range(12):
            x = start_x + (m_idx * col_width)
            m_num = m_idx + 1
            num_days = calendar.monthrange(2026, m_num)[1]
            
            # Skip invalid days
            if day > num_days and day < 32:
                 svg.append(f'<rect x="{x}" y="{y}" width="{col_width-12}" height="{row_height-4}" rx="4" fill="none" />')
                 continue
            if day == 32: continue

            dt = date(2026, m_num, day)
            is_weekend = dt.weekday() >= 5
            
            # --- CELL COLOR LOGIC ---
            # Standard colors
            bg_evens = "#ffffff"
            bg_odds = "#f4f4f4" # Subtle light grey
            
            weekend_evens = "#f7f7f7"
            weekend_odds = "#ebebeb"
            
            # Determine base fill
            is_even_month = (m_idx % 2 == 0)
            
            if is_even_month:
                fill = weekend_evens if is_weekend else bg_evens
            else:
                fill = weekend_odds if is_weekend else bg_odds
                
            stroke = PALETTE["grid_line"]
            
            # Overrides
            for start, end, name in closed_periods:
                if start <= dt <= end:
                    fill = "#ebf5df" 
                    break
            
            if (m_num, day) in bank_holidays:
                fill = PALETTE["accent_hol"]
            
            svg.append(f'<rect x="{x}" y="{y}" width="{col_width-12}" height="{row_height-4}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1" />')
            
            # Date
            day_str = dt.strftime("%a")
            svg.append(f'<text x="{x + 8}" y="{y + 18}" {STYLE_ATTRS["day_num"]} font-size="14">{day}</text>')
            svg.append(f'<text x="{x + 8}" y="{y + 30}" {STYLE_ATTRS["day_name"]}>{day_str}</text>')
            
            # Events
            event_text = ""
            current_style = STYLE_ATTRS["event_term"]
            
            if (m_num, day) in birthdays:
                event_text = f"{birthdays[(m_num, day)]}!"
                current_style = STYLE_ATTRS["event_birthday"]
            elif (m_num, day) in bank_holidays:
                event_text = bank_holidays[(m_num, day)]
            elif (m_num, day) in events:
                event_text = events[(m_num, day)]
            
            if event_text:
                lines = textwrap.wrap(event_text, width=15) 
                
                start_label_y = y + 11 
                line_spacing = 9
                
                # Align to top-right
                text_anchor_evt = "end"
                text_x_evt = x + col_width - 16
                
                for idx, line in enumerate(lines[:2]): 
                    safe_line = html.escape(line)
                    svg.append(f'<text x="{text_x_evt}" y="{start_label_y + (idx * line_spacing)}" {current_style} text-anchor="{text_anchor_evt}">{safe_line}</text>')

            # Quotes
            if (m_num, day) in daily_quotes:
                raw_quote = daily_quotes[(m_num, day)]
                quoted = f'"{raw_quote}"'
                wrapped = textwrap.wrap(quoted, width=10)
                
                # Bottom aligned, Right aligned
                quote_x = x + col_width - 16
                
                for i, line in enumerate(reversed(wrapped)):
                    y_pos = y + row_height - 8 - (i * 9)
                    svg.append(f'<text x="{quote_x}" y="{y_pos}" {STYLE_ATTRS["quote"]} text-anchor="end">{html.escape(line)}</text>')

    # Footer (Chronological Movie List) - Moved UP, Removed Header
    movie_list_1 = "E.T. (1982) • Sixteen Candles (1984) • The Karate Kid (1984) • The Breakfast Club (1985) • Back to the Future (1985)"
    movie_list_2 = "Ferris Bueller's Day Off (1986) • Top Gun (1986) • The Princess Bride (1987) • Dirty Dancing (1987) • Bill & Ted (1989)"
    
    svg.append(f'<text x="{width/2}" y="{height - 55}" {STYLE_ATTRS["footer"]} text-anchor="middle" font-size="18">{html.escape(movie_list_1)}</text>')
    svg.append(f'<text x="{width/2}" y="{height - 30}" {STYLE_ATTRS["footer"]} text-anchor="middle" font-size="18">{html.escape(movie_list_2)}</text>')
    
    svg.append('</svg>')
    
    try:
        with open("planner_2026.svg", "w", encoding="utf-8") as f:
            for line in svg:
                f.write(line + "\n")
        print("Successfully generated custom designer planner_2026.svg")
    except Exception as e:
        print(f"Error writing file: {e}")

if __name__ == "__main__":
    generate_designer_planner()
