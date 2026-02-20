import json
import re
from datetime import datetime
import os
import requests

# Fetch once globally
try:
    live_rates = requests.get('https://open.er-api.com/v6/latest/USD').json()['rates']
except Exception as e:
    print("Warning: Could not fetch live rates:", e)
    live_rates = {}

def parse_paid_amount(paid_str):
    # e.g., 'A$20.00' -> ('A$', 20.00)
    match = re.search(r'([^\d.,]+)([\d.,]+)', paid_str.replace('\xa0', ' '))
    if not match:
        return 'UNKNOWN', 0.0
    
    currency = match.group(1).strip()
    val_str = match.group(2).replace(',', '')
    
    try:
        val = float(val_str)
    except Exception:
        val = 0.0
        
    return currency, val

def convert_to_usd(currency_symbol, val):
    # Mapping symbols to ISO 4217 text codes
    sym_to_code = {
        '$': 'USD', 'USD': 'USD', 'US$': 'USD',
        'A$': 'AUD',
        'CA$': 'CAD', 'C$': 'CAD',
        '€': 'EUR',
        '£': 'GBP',
        'MX$': 'MXN',
        'CLP': 'CLP',
        '₪': 'ILS',
        'R$': 'BRL',
        '¥': 'JPY',
        'NOK': 'NOK',
        'SEK': 'SEK',
        'DKK': 'DKK',
        'NZ$': 'NZD',
        '₹': 'INR',
        'TRY': 'TRY',
        'COP': 'COP',
        'CZK': 'CZK',
        'PEN': 'PEN',
        'CHF': 'CHF'
    }
    
    iso_code = sym_to_code.get(currency_symbol)
    if not iso_code:
        print(f"WARNING: Unknown currency symbol '{currency_symbol}'. Using 1:1.")
        return val
        
    rate_to_usd = live_rates.get(iso_code)
    if not rate_to_usd:
        print(f"WARNING: No live rate for '{iso_code}'. Using 1:1.")
        return val
        
    # Example: if 1 USD = 36.5 TRY, then amount in USD is TRY amount / 36.5
    return val / rate_to_usd

def main():
    try:
        md_content = "# Detailed Super Thanks Donations List\n\n"
        md_content += "| Date | Donator | Original Amount | USD Amount |\n"
        md_content += "|---|---|---|---|\n"
        
        total_usd = 0.0
        donations = []
        
        with open('comments.json', 'r', encoding='utf-8') as f:
            for line in f:
                if not line.strip():
                    continue
                c = json.loads(line)
        
                paid = c.get('paid')
                if paid:
                    author = c.get('author', 'Unknown')
                    timestamp = c.get('time_parsed')
                    time_text = c.get('time', '')
                    
                    if timestamp:
                        dt = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
                    else:
                        dt = time_text
                    
                    currency, original_amt = parse_paid_amount(paid)
                    usd_amt = convert_to_usd(currency, original_amt)
                    
                    donations.append({
                        'dt': dt,
                        'author': author,
                        'paid_str': paid,
                        'usd_amt': usd_amt,
                        'timestamp': timestamp or 0
                    })
                    total_usd += usd_amt

        donations.sort(key=lambda x: x['timestamp'])
        
        for d in donations:
            md_content += f"| {d['dt']} | {d['author']} | {d['paid_str']} | ${d['usd_amt']:.2f} |\n"
                
        md_content += f"\n**Total Donations sum:** ${total_usd:.2f} USD\n"
        
        output_path = r'C:\Users\xgila\Documents\YTCount\detailed_donations.md'
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
            
        print(f"Successfully processed {len(donations)} Super Thanks.\nTotal Sum: ${total_usd:.2f} USD.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
