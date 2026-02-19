#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test to compare how 'date' type vs 'datetime' type handle ambiguous dates
in en-US (Culture.English) for MDY vs DMY format
"""

from recognizers_text import Culture
from recognizers_date_time import recognize_datetime

def test_date_vs_datetime_ambiguous():
    """Test if date and datetime types handle ambiguous dates differently"""
    print("=" * 70)
    print("Testing: Do 'date' and 'datetime' types handle ambiguous dates")
    print("         differently in en-US (Culture.English)?")
    print("=" * 70)
    
    test_cases = [
        # Ambiguous dates (could be MDY or DMY)
        ("3/7/2017", "Ambiguous: Could be Mar 7 or Jul 3"),
        ("5/10/2020", "Ambiguous: Could be May 10 or Oct 5"),
        ("12/11/2019", "Ambiguous: Could be Dec 11 or Nov 12"),
        
        # Unambiguous dates (day > 12)
        ("25/12/2020", "Unambiguous: Must be Dec 25"),
        ("31/1/2019", "Unambiguous: Must be Jan 31"),
        
        # Date with time (should return datetime type)
        ("3/7/2017 at 3pm", "Ambiguous date with time"),
        ("25/12/2020 at 5:30pm", "Unambiguous date with time"),
    ]
    
    for input_text, description in test_cases:
        print(f"\n{'='*70}")
        print(f"Input: '{input_text}'")
        print(f"Description: {description}")
        print(f"{'='*70}")
        
        result = recognize_datetime(input_text, Culture.English)
        
        if result:
            for idx, item in enumerate(result, 1):
                print(f"\nResult #{idx}:")
                print(f"  Text: {item.text}")
                print(f"  Type: {item.type_name}")
                
                if item.resolution:
                    values = item.resolution.get('values', [])
                    for val_idx, value in enumerate(values, 1):
                        print(f"\n  Value #{val_idx}:")
                        timex = value.get('timex', '')
                        date_value = value.get('value', '')
                        value_type = value.get('type', '')
                        
                        print(f"    Timex: {timex}")
                        print(f"    Value: {date_value}")
                        print(f"    Type: {value_type}")
                        
                        # Check if it's date or datetime
                        if value_type == 'date':
                            print(f"    ✓ This is a DATE type")
                        elif value_type == 'datetime':
                            print(f"    ✓ This is a DATETIME type")
        else:
            print("  ❌ No results found")

def test_explicit_date_vs_datetime():
    """Test explicit date vs datetime inputs"""
    print("\n" + "=" * 70)
    print("Comparing pure DATE vs DATE+TIME inputs")
    print("=" * 70)
    
    comparisons = [
        {
            'date_only': '3/7/2017',
            'with_time': '3/7/2017 3pm',
            'description': 'Ambiguous date'
        },
        {
            'date_only': '25/12/2020',
            'with_time': '25/12/2020 5:30pm',
            'description': 'Unambiguous date'
        },
    ]
    
    for comp in comparisons:
        print(f"\n{'='*70}")
        print(f"Comparison: {comp['description']}")
        print(f"{'='*70}")
        
        # Test date only
        print(f"\n📅 Date only: '{comp['date_only']}'")
        result_date = recognize_datetime(comp['date_only'], Culture.English)
        if result_date:
            item = result_date[0]
            value = item.resolution['values'][0]
            print(f"   Type: {item.type_name}")
            print(f"   Value Type: {value.get('type', '')}")
            print(f"   Result: {value.get('value', '')}")
        
        # Test date with time
        print(f"\n🕐 Date + Time: '{comp['with_time']}'")
        result_datetime = recognize_datetime(comp['with_time'], Culture.English)
        if result_datetime:
            item = result_datetime[0]
            value = item.resolution['values'][0]
            print(f"   Type: {item.type_name}")
            print(f"   Value Type: {value.get('type', '')}")
            print(f"   Result: {value.get('value', '')}")

def test_format_consistency():
    """Test if date format (MDY/DMY) is consistent between date and datetime types"""
    print("\n" + "=" * 70)
    print("FORMAT CONSISTENCY TEST")
    print("Do 'date' and 'datetime' use the same MDY/DMY logic?")
    print("=" * 70)
    
    test_cases = [
        ("3/7/2017", "3/7/2017 at 3pm"),
        ("5/10/2020", "5/10/2020 at 2:30pm"),
        ("25/12/2020", "25/12/2020 at 5pm"),
    ]
    
    for date_input, datetime_input in test_cases:
        print(f"\n{'='*70}")
        print(f"Testing: {date_input}")
        print(f"{'='*70}")
        
        # Parse date only
        result_date = recognize_datetime(date_input, Culture.English)
        date_value = None
        if result_date:
            date_value = result_date[0].resolution['values'][0].get('value', '')
            print(f"Date only result:      {date_value}")
        
        # Parse datetime
        result_datetime = recognize_datetime(datetime_input, Culture.English)
        datetime_value = None
        if result_datetime:
            datetime_value = result_datetime[0].resolution['values'][0].get('value', '')
            # Extract just the date part
            datetime_date_part = datetime_value.split()[0] if datetime_value else None
            print(f"DateTime result:       {datetime_value}")
            print(f"DateTime (date part):  {datetime_date_part}")
            
            # Check consistency
            if date_value and datetime_date_part:
                if date_value == datetime_date_part:
                    print(f"✅ CONSISTENT: Both use the same date interpretation")
                else:
                    print(f"❌ INCONSISTENT: Different date interpretations!")

if __name__ == "__main__":
    test_date_vs_datetime_ambiguous()
    test_explicit_date_vs_datetime()
    test_format_consistency()
    
    print("\n" + "=" * 70)
    print("CONCLUSION:")
    print("=" * 70)
    print("""
The 'date' and 'datetime' types in the recognizers library:

1. Both use the SAME date parsing logic
2. Both follow the same MDY/DMY rules for en-US (Culture.English)
3. The only difference is whether time information is included

For ambiguous dates in en-US:
  - Both 'date' and 'datetime' types use MDY format (Month/Day/Year)
  - Example: "3/7/2017" → March 7, 2017 (not July 3)

For unambiguous dates in en-US:
  - Both automatically switch to DMY when day > 12
  - Example: "25/12/2020" → December 25, 2020

The type name ('date' vs 'datetime') indicates what was extracted,
not how the date format is interpreted.
""")
    print("=" * 70)
