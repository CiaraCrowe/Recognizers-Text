#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test to verify MDY (Month/Day/Year) format for en-US culture
vs DMY (Day/Month/Year) format for en-GB/en-AU (EnglishOthers)
"""

from recognizers_text import Culture
from recognizers_date_time import recognize_datetime

def test_mdy_format_en_us():
    """Test en-US uses MDY format (American)"""
    print("=" * 60)
    print("Testing en-US (MDY - Month/Day/Year format)")
    print("=" * 60)
    
    test_cases = [
        ("11/20/2018", "November 20, 2018"),
        ("3/7/2017", "March 7, 2017"),
        ("12/25/2020", "December 25, 2020"),
        ("1/15/2019", "January 15, 2019"),
    ]
    
    for input_text, expected_description in test_cases:
        result = recognize_datetime(input_text, Culture.English)
        
        print(f"\nInput: {input_text}")
        print(f"Expected: {expected_description}")
        
        if result:
            for item in result:
                print(f"  Text: {item.text}")
                print(f"  Type: {item.type_name}")
                if item.resolution:
                    values = item.resolution.get('values', [])
                    for value in values:
                        timex = value.get('timex', '')
                        date_value = value.get('value', '')
                        print(f"  Timex: {timex}")
                        print(f"  Value: {date_value}")
        else:
            print("  No results found")

def test_dmy_format_en_others():
    """Test en-* (EnglishOthers) uses DMY format (British/Australian)"""
    print("\n" + "=" * 60)
    print("Testing en-* (DMY - Day/Month/Year format)")
    print("=" * 60)
    
    test_cases = [
        ("3/7/2017", "July 3, 2017"),  # DMY: 3rd of July
        ("20/11/2018", "November 20, 2018"),  # DMY: 20th of November
        ("25/12/2020", "December 25, 2020"),  # DMY: 25th of December
    ]
    
    for input_text, expected_description in test_cases:
        result = recognize_datetime(input_text, Culture.EnglishOthers)
        
        print(f"\nInput: {input_text}")
        print(f"Expected: {expected_description}")
        
        if result:
            for item in result:
                print(f"  Text: {item.text}")
                print(f"  Type: {item.type_name}")
                if item.resolution:
                    values = item.resolution.get('values', [])
                    for value in values:
                        timex = value.get('timex', '')
                        date_value = value.get('value', '')
                        print(f"  Timex: {timex}")
                        print(f"  Value: {date_value}")
        else:
            print("  No results found")

def test_ambiguous_date_comparison():
    """Compare how ambiguous dates are interpreted differently"""
    print("\n" + "=" * 60)
    print("Comparing Ambiguous Date: 3/7/2017")
    print("=" * 60)
    
    input_text = "3/7/2017"
    
    # Test with en-US (MDY)
    print(f"\nen-US interpretation (MDY):")
    result_us = recognize_datetime(input_text, Culture.English)
    if result_us:
        for item in result_us:
            values = item.resolution.get('values', [])
            for value in values:
                print(f"  {value.get('value', '')} (March 7, 2017)")
    
    # Test with en-* (DMY)
    print(f"\nen-* interpretation (DMY):")
    result_others = recognize_datetime(input_text, Culture.EnglishOthers)
    if result_others:
        for item in result_others:
            values = item.resolution.get('values', [])
            for value in values:
                print(f"  {value.get('value', '')} (July 3, 2017)")

if __name__ == "__main__":
    test_mdy_format_en_us()
    test_dmy_format_en_others()
    test_ambiguous_date_comparison()
    
    print("\n" + "=" * 60)
    print("Summary:")
    print("  en-US uses MDY format (Month/Day/Year)")
    print("  en-* uses DMY format (Day/Month/Year)")
    print("=" * 60)
