import json
import re
from datetime import datetime
import os

def parse_amounts(text):
    amounts = []
    
    # Match symbols: $, €, £, ¥
    symbol_matches = re.findall(r'([$€£¥])\s*(\d+(?:[.,]\d+)?)', text)
    for sym, val_str in symbol_matches:
        val = float(val_str.replace(',', '.'))
        if sym == '$': amounts.append((f"${val:.2f}", val))
        elif sym == '€': amounts.append((f"€{val:.2f}", val * 1.05)) # Approximate EUR to USD
        elif sym == '£': amounts.append((f"£{val:.2f}", val * 1.25)) # Approximate GBP to USD
        elif sym == '¥': amounts.append((f"¥{val:.2f}", val * 0.0065)) # Approximate JPY to USD
        
    # Match text currencies: USD, EUR, etc.
    text_matches = re.findall(r'(\d+(?:[.,]\d+)?)\s*(USD|EUR|GBP|JPY|CAD|AUD)\b', text, re.IGNORECASE)
    for val_str, curr in text_matches:
        val = float(val_str.replace(',', '.'))
        curr = curr.upper()
        if curr == 'USD': amounts.append((f"{val:.2f} USD", val))
        elif curr == 'EUR': amounts.append((f"{val:.2f} EUR", val * 1.05))
        elif curr == 'GBP': amounts.append((f"{val:.2f} GBP", val * 1.25))
        elif curr == 'JPY': amounts.append((f"{val:.2f} JPY", val * 0.0065))
        elif curr == 'CAD': amounts.append((f"{val:.2f} CAD", val * 0.70))
        elif curr == 'AUD': amounts.append((f"{val:.2f} AUD", val * 0.63))
        
    return amounts

def main():
    try:
        with open('video_info.json', 'r', encoding='utf-16') as f:
            data = json.load(f)
        
        comments = data.get('comments', [])
        
        md_content = "# Detailed Donations List\n\n"
        md_content += "| Date | Donator | Original Amount | USD Amount |\n"
        md_content += "|---|---|---|---|\n"
        
        total_usd = 0.0
        
        for c in comments:
            text = c.get('text', '')
            author = c.get('author', 'Unknown')
            timestamp = c.get('timestamp')
            
            if timestamp:
                dt = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
            else:
                dt = c.get('time_text', '')
            
            amounts = parse_amounts(text)
            if any(keyword in text.lower() for keyword in ['donated', 'donation', 'superchat', 'super chat', 'tip']) or amounts:
                for orig_amt, usd_amt in amounts:
                    if usd_amt > 0:
                        md_content += f"| {dt} | {author} | {orig_amt} | ${usd_amt:.2f} |\n"
                        total_usd += usd_amt
        
        md_content += f"\n**Total Donations sum:** ${total_usd:.2f} USD\n"
        
        output_path = r'C:\Users\xgila\.gemini\antigravity\brain\08d70b91-341b-46b8-a7eb-bbbe0aa64a09\detailed_donations.md'
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
            
        print(f"Successfully generated detailed_donations.md with sum: ${total_usd:.2f}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
