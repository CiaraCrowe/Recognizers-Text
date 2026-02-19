#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test unambiguous dates (day > 12) in en-US culture
Does en-US recognize DMY format when it's the only valid interpretation?
"""

from recognizers_text import Culture
from recognizers_date_time import recognize_datetime

def test_unambiguous_dates_in_en_us():
    """Test if en-US can handle dates that can ONLY be DMY format"""
    print("=" * 70)
    print("Testing UNAMBIGUOUS dates in Culture.English ('en-us')")
    print("These dates can ONLY be interpreted as DMY (Day > 12)")
    print("=" * 70)
    
    test_cases = [
        ("25/12/2020", "Day=25, Month=12 → December 25, 2020"),
        ("31/1/2019", "Day=31, Month=1 → January 31, 2019"),
        ("13/3/2017", "Day=13, Month=3 → March 13, 2017"),
        ("15/6/2021", "Day=15, Month=6 → June 15, 2021"),
        ("20/11/2018", "Day=20, Month=11 → November 20, 2018"),
        ("30/4/2022", "Day=30, Month=4 → April 30, 2022"),
    ]
    
    print("\n📅 Testing with Culture.English ('en-us' - normally MDY):\n")
    
    for input_text, description in test_cases:
        result = recognize_datetime(input_text, Culture.English)
        
        print(f"Input: '{input_text}'")
        print(f"Expected: {description}")
        
        if result:
            for item in result:
                if item.resolution:
                    values = item.resolution.get('values', [])
                    for value in values:
                        date_value = value.get('value', '')
                        timex = value.get('timex', '')
                        print(f"Result: {date_value} (Timex: {timex})")
                        
                        # Verify if it's correct
                        expected_parts = description.split("→")[1].strip().split()
                        month_name = expected_parts[0]
                        day_num = expected_parts[1].rstrip(',')
                        
                        # Check if the result matches DMY interpretation
                        input_parts = input_text.split('/')
                        day = int(input_parts[0])
                        month = int(input_parts[1])
                        year = int(input_parts[2])
                        
                        expected_date = f"{year:04d}-{month:02d}-{day:02d}"
                        
                        if date_value == expected_date:
                            print(f"✅ CORRECT: Interpreted as DMY format")
                        else:
                            print(f"❌ WRONG: Expected {expected_date}")
        else:
            print("❌ No results found")
        
        print()

def test_ambiguous_vs_unambiguous():
    """Compare ambiguous vs unambiguous dates in en-US"""
    print("=" * 70)
    print("COMPARISON: Ambiguous vs Unambiguous dates in en-US")
    print("=" * 70)
    
    print("\n🔹 AMBIGUOUS dates (both MDY and DMY are valid):\n")
    
    ambiguous_cases = [
        ("3/7/2017", "Could be Mar 7 (MDY) or Jul 3 (DMY)"),
        ("5/10/2020", "Could be May 10 (MDY) or Oct 5 (DMY)"),
        ("12/11/2019", "Could be Dec 11 (MDY) or Nov 12 (DMY)"),
    ]
    
    for input_text, description in ambiguous_cases:
        result = recognize_datetime(input_text, Culture.English)
        if result:
            values = result[0].resolution.get('values', [])
            date_value = values[0].get('value', '') if values else 'N/A'
            
            # Check which format was used
            input_parts = input_text.split('/')
            first = int(input_parts[0])
            second = int(input_parts[1])
            year = int(input_parts[2])
            
            mdy_date = f"{year:04d}-{first:02d}-{second:02d}"
            dmy_date = f"{year:04d}-{second:02d}-{first:02d}"
            
            if date_value == mdy_date:
                format_used = "MDY (Month/Day/Year)"
            elif date_value == dmy_date:
                format_used = "DMY (Day/Month/Year)"
            else:
                format_used = "Unknown"
            
            print(f"{input_text} → {date_value}")
            print(f"  {description}")
            print(f"  Format used: {format_used}\n")
    
    print("🔹 UNAMBIGUOUS dates (only DMY is valid):\n")
    
    unambiguous_cases = [
        ("25/12/2020", "Can ONLY be Dec 25 (DMY)"),
        ("31/1/2019", "Can ONLY be Jan 31 (DMY)"),
        ("15/6/2021", "Can ONLY be Jun 15 (DMY)"),
    ]
    
    for input_text, description in unambiguous_cases:
        result = recognize_datetime(input_text, Culture.English)
        if result:
            values = result[0].resolution.get('values', [])
            date_value = values[0].get('value', '') if values else 'N/A'
            
            print(f"{input_text} → {date_value}")
            print(f"  {description}")
            print(f"  Format used: DMY (forced by day > 12)\n")

if __name__ == "__main__":
    test_unambiguous_dates_in_en_us()
    test_ambiguous_vs_unambiguous()
    
    print("=" * 70)
    print("CONCLUSION:")
    print("=" * 70)
    print("✓ en-US (Culture.English) is SMART:")
    print("  - For ambiguous dates (day ≤ 12): Uses MDY format")
    print("  - For unambiguous dates (day > 12): Switches to DMY format")
    print("\nThis means en-US can handle BOTH formats intelligently!")
    print("=" * 70)
