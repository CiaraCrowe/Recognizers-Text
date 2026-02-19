#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test Python's built-in datetime module to see if it has the same
intelligent date format handling as Microsoft Recognizers
"""

from datetime import datetime

def test_builtin_datetime_strptime():
    """Test Python's datetime.strptime() with different formats"""
    print("=" * 70)
    print("Testing Python's Built-in datetime.strptime()")
    print("=" * 70)
    
    test_cases = [
        ("3/7/2017", "%m/%d/%Y", "MDY format (Month/Day/Year)"),
        ("3/7/2017", "%d/%m/%Y", "DMY format (Day/Month/Year)"),
        ("25/12/2020", "%m/%d/%Y", "MDY format (should FAIL - month can't be 25)"),
        ("25/12/2020", "%d/%m/%Y", "DMY format (should work)"),
    ]
    
    for date_str, format_str, description in test_cases:
        print(f"\nInput: '{date_str}'")
        print(f"Format: {format_str} ({description})")
        
        try:
            result = datetime.strptime(date_str, format_str)
            print(f"✅ Success: {result.strftime('%Y-%m-%d')} ({result.strftime('%B %d, %Y')})")
        except ValueError as e:
            print(f"❌ Failed: {e}")

def test_automatic_detection():
    """Test if datetime can automatically detect format"""
    print("\n" + "=" * 70)
    print("Can datetime automatically detect the format?")
    print("=" * 70)
    
    print("\nTrying to parse '25/12/2020' without specifying format...")
    print("(This will fail - datetime requires explicit format)")
    
    try:
        # This will fail because datetime doesn't auto-detect
        result = datetime.strptime("25/12/2020", "%m/%d/%Y")
        print(f"Result: {result}")
    except ValueError as e:
        print(f"❌ Error: {e}")
        print("\n💡 datetime.strptime() requires you to specify the exact format!")

def test_dateutil_parser():
    """Test if dateutil.parser can intelligently parse dates"""
    print("\n" + "=" * 70)
    print("Testing dateutil.parser (if available)")
    print("=" * 70)
    
    try:
        from dateutil import parser
        
        test_cases = [
            ("3/7/2017", "Ambiguous date"),
            ("25/12/2020", "Unambiguous date (day > 12)"),
            ("31/1/2019", "Unambiguous date (day > 12)"),
            ("12/25/2020", "Unambiguous date (month > 12)"),
        ]
        
        print("\nUsing dateutil.parser.parse() with default settings:")
        print("(Note: dateutil defaults to MDY for ambiguous dates in US locale)\n")
        
        for date_str, description in test_cases:
            try:
                # Default behavior
                result = parser.parse(date_str)
                print(f"Input: '{date_str}' ({description})")
                print(f"  Result: {result.strftime('%Y-%m-%d')} ({result.strftime('%B %d, %Y')})")
            except Exception as e:
                print(f"Input: '{date_str}' - ❌ Error: {e}")
        
        print("\n" + "-" * 70)
        print("Using dateutil.parser.parse() with dayfirst=True (DMY):")
        print("-" * 70 + "\n")
        
        for date_str, description in test_cases:
            try:
                # Force DMY interpretation
                result = parser.parse(date_str, dayfirst=True)
                print(f"Input: '{date_str}' ({description})")
                print(f"  Result: {result.strftime('%Y-%m-%d')} ({result.strftime('%B %d, %Y')})")
            except Exception as e:
                print(f"Input: '{date_str}' - ❌ Error: {e}")
                
    except ImportError:
        print("\n⚠️  dateutil is not installed")
        print("Install with: pip install python-dateutil")

def comparison_summary():
    """Summary comparison"""
    print("\n" + "=" * 70)
    print("COMPARISON SUMMARY")
    print("=" * 70)
    
    print("""
┌─────────────────────────────────────────────────────────────────────┐
│ Python's Built-in datetime.strptime()                               │
├─────────────────────────────────────────────────────────────────────┤
│ ❌ NOT intelligent - requires explicit format string                │
│ ❌ Cannot auto-detect MDY vs DMY                                     │
│ ❌ Will fail if format doesn't match                                 │
│                                                                      │
│ Example:                                                             │
│   datetime.strptime("25/12/2020", "%m/%d/%Y")  → ValueError         │
│   datetime.strptime("25/12/2020", "%d/%m/%Y")  → Success            │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ dateutil.parser.parse()                                              │
├─────────────────────────────────────────────────────────────────────┤
│ ✅ More intelligent - tries to parse automatically                   │
│ ⚠️  Defaults to MDY for ambiguous dates (US locale)                 │
│ ✅ Can be configured with dayfirst=True for DMY                      │
│ ⚠️  Still makes assumptions, not as smart as Recognizers            │
│                                                                      │
│ Example:                                                             │
│   parser.parse("25/12/2020")                → Dec 25, 2020           │
│   parser.parse("3/7/2017")                  → Mar 7, 2017 (MDY)     │
│   parser.parse("3/7/2017", dayfirst=True)   → Jul 3, 2017 (DMY)     │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ Microsoft Recognizers (recognizers_date_time)                        │
├─────────────────────────────────────────────────────────────────────┤
│ ✅ MOST intelligent - context-aware parsing                          │
│ ✅ Culture-specific (en-US uses MDY, en-* uses DMY)                  │
│ ✅ Automatically switches format for unambiguous dates               │
│ ✅ Handles natural language ("next Tuesday", "in 3 days")            │
│                                                                      │
│ Example (Culture.English):                                           │
│   "25/12/2020" → Dec 25, 2020 (auto-detects DMY)                    │
│   "3/7/2017"   → Mar 7, 2017 (uses MDY for ambiguous)               │
│   "next week"  → Calculates actual date                              │
└─────────────────────────────────────────────────────────────────────┘
""")

if __name__ == "__main__":
    test_builtin_datetime_strptime()
    test_automatic_detection()
    test_dateutil_parser()
    comparison_summary()
    
    print("\n" + "=" * 70)
    print("CONCLUSION:")
    print("=" * 70)
    print("""
NO, Python's built-in datetime is NOT the same as Microsoft Recognizers!

Built-in datetime:
  - Requires explicit format specification
  - No automatic format detection
  - Will fail on format mismatch

Microsoft Recognizers:
  - Intelligent, context-aware parsing
  - Automatically handles both MDY and DMY
  - Culture-specific behavior
  - Much more user-friendly!
""")
    print("=" * 70)
