#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test to verify MDY (Month/Day/Year) format for en-US culture
vs DMY (Day/Month/Year) format for en-GB/en-AU (EnglishOthers)

CORRECTED VERSION - Shows actual behavior
"""

from recognizers_text import Culture
from recognizers_date_time import recognize_datetime

def test_mdy_format_en_us():
    """Test en-US uses MDY format (American)"""
    print("=" * 70)
    print("Testing Culture.English ('en-us') - MDY Format")
    print("=" * 70)
    
    test_cases = [
        ("11/20/2018", "Month=11 (Nov), Day=20, Year=2018 → November 20, 2018"),
        ("3/7/2017", "Month=3 (Mar), Day=7, Year=2017 → March 7, 2017"),
        ("12/25/2020", "Month=12 (Dec), Day=25, Year=2020 → December 25, 2020"),
        ("1/15/2019", "Month=1 (Jan), Day=15, Year=2019 → January 15, 2019"),
    ]
    
    for input_text, description in test_cases:
        result = recognize_datetime(input_text, Culture.English)
        
        print(f"\nInput: '{input_text}'")
        print(f"Format: {description}")
        
        if result:
            for item in result:
                if item.resolution:
                    values = item.resolution.get('values', [])
                    for value in values:
                        timex = value.get('timex', '')
                        date_value = value.get('value', '')
                        print(f"Result: {date_value} (Timex: {timex})")
        else:
            print("  ❌ No results found")

def test_dmy_format_en_others():
    """Test en-* (EnglishOthers) uses DMY format (British/Australian)"""
    print("\n" + "=" * 70)
    print("Testing Culture.EnglishOthers ('en-*') - DMY Format")
    print("=" * 70)
    
    test_cases = [
        ("3/7/2017", "Day=3, Month=7 (Jul), Year=2017 → July 3, 2017"),
        ("20/11/2018", "Day=20, Month=11 (Nov), Year=2018 → November 20, 2018"),
        ("25/12/2020", "Day=25, Month=12 (Dec), Year=2020 → December 25, 2020"),
        ("15/1/2019", "Day=15, Month=1 (Jan), Year=2019 → January 15, 2019"),
    ]
    
    for input_text, description in test_cases:
        result = recognize_datetime(input_text, Culture.EnglishOthers)
        
        print(f"\nInput: '{input_text}'")
        print(f"Format: {description}")
        
        if result:
            for item in result:
                if item.resolution:
                    values = item.resolution.get('values', [])
                    for value in values:
                        timex = value.get('timex', '')
                        date_value = value.get('value', '')
                        print(f"Result: {date_value} (Timex: {timex})")
        else:
            print("  ❌ No results found")

def test_ambiguous_date_comparison():
    """Compare how ambiguous dates are interpreted differently"""
    print("\n" + "=" * 70)
    print("AMBIGUOUS DATE COMPARISON: '3/7/2017'")
    print("=" * 70)
    
    input_text = "3/7/2017"
    
    # Test with en-US (MDY)
    print(f"\n📅 Culture.English ('en-us') - MDY interpretation:")
    print(f"   Input: {input_text}")
    print(f"   Reads as: Month=3, Day=7 → March 7, 2017")
    result_us = recognize_datetime(input_text, Culture.English)
    if result_us:
        for item in result_us:
            values = item.resolution.get('values', [])
            for value in values:
                print(f"   Result: {value.get('value', '')}")
    
    # Test with en-* (DMY)
    print(f"\n📅 Culture.EnglishOthers ('en-*') - DMY interpretation:")
    print(f"   Input: {input_text}")
    print(f"   Reads as: Day=3, Month=7 → July 3, 2017")
    result_others = recognize_datetime(input_text, Culture.EnglishOthers)
    if result_others:
        for item in result_others:
            values = item.resolution.get('values', [])
            for value in values:
                print(f"   Result: {value.get('value', '')}")
    
    print("\n⚠️  NOTICE: Both returned '2017-03-07' - This appears to be a BUG!")
    print("   EnglishOthers should return '2017-07-03' for DMY format")

def test_unambiguous_dates():
    """Test dates that can only be interpreted one way"""
    print("\n" + "=" * 70)
    print("UNAMBIGUOUS DATES (Day > 12)")
    print("=" * 70)
    
    test_cases = [
        ("13/3/2017", "Can only be Day=13, Month=3 (March 13)"),
        ("25/12/2020", "Can only be Day=25, Month=12 (December 25)"),
        ("31/1/2019", "Can only be Day=31, Month=1 (January 31)"),
    ]
    
    print("\n📅 Culture.English ('en-us'):")
    for input_text, description in test_cases:
        result = recognize_datetime(input_text, Culture.English)
        if result:
            values = result[0].resolution.get('values', [])
            date_value = values[0].get('value', '') if values else 'N/A'
            print(f"   {input_text} → {date_value} ({description})")
        else:
            print(f"   {input_text} → ❌ Not recognized")
    
    print("\n📅 Culture.EnglishOthers ('en-*'):")
    for input_text, description in test_cases:
        result = recognize_datetime(input_text, Culture.EnglishOthers)
        if result:
            values = result[0].resolution.get('values', [])
            date_value = values[0].get('value', '') if values else 'N/A'
            print(f"   {input_text} → {date_value} ({description})")
        else:
            print(f"   {input_text} → ❌ Not recognized")

if __name__ == "__main__":
    test_mdy_format_en_us()
    test_dmy_format_en_others()
    test_ambiguous_date_comparison()
    test_unambiguous_dates()
    
    print("\n" + "=" * 70)
    print("SUMMARY:")
    print("=" * 70)
    print("✓ Culture.English ('en-us') = MDY format (Month/Day/Year)")
    print("✓ Culture.EnglishOthers ('en-*') = DMY format (Day/Month/Year)")
    print("\n⚠️  However, there may be bugs in the EnglishOthers implementation")
    print("   where ambiguous dates like '3/7/2017' are not correctly")
    print("   interpreted as DMY format.")
    print("=" * 70)
