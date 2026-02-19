#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test currency edge cases to see what actually works vs what's documented as NotSupported
"""

from recognizers_text import Culture
from recognizers_number_with_unit import recognize_currency

def test_compound_currency():
    """Test compound currency expressions like '15 dollars 50'"""
    print("=" * 70)
    print("Testing Compound Currency Expressions")
    print("=" * 70)
    
    test_cases = [
        "15 dollars 50",
        "15 dollars and 50",
        "it costs only 15 dollars and 15",
        "it costs only 15 dollars 50",
        "The subscription will increase to 17 USD 25",
        "10 $ 30 cent",
    ]
    
    for input_text in test_cases:
        print(f"\n{'='*70}")
        print(f"Input: '{input_text}'")
        print(f"{'='*70}")
        
        result = recognize_currency(input_text, Culture.English)
        
        if result:
            print(f"✅ Found {len(result)} result(s):")
            for idx, item in enumerate(result, 1):
                print(f"\n  Result #{idx}:")
                print(f"    Text: '{item.text}'")
                print(f"    Start: {item.start}, End: {item.end}")
                print(f"    Value: {item.resolution.get('value', 'N/A')}")
                print(f"    Unit: {item.resolution.get('unit', 'N/A')}")
                if 'isoCurrency' in item.resolution:
                    print(f"    ISO: {item.resolution.get('isoCurrency', 'N/A')}")
        else:
            print("❌ No results found")

def test_iso_before_number():
    """Test ISO currency code before number"""
    print("\n" + "=" * 70)
    print("Testing ISO Currency Code BEFORE Number")
    print("=" * 70)
    
    test_cases = [
        "USD 200",
        "EUR 125",
        "GBP 350",
        "I would like to buy this item for USD 200",
        "The price is EUR 125",
    ]
    
    for input_text in test_cases:
        print(f"\n{'='*70}")
        print(f"Input: '{input_text}'")
        print(f"{'='*70}")
        
        result = recognize_currency(input_text, Culture.English)
        
        if result:
            print(f"✅ Found {len(result)} result(s):")
            for idx, item in enumerate(result, 1):
                print(f"\n  Result #{idx}:")
                print(f"    Text: '{item.text}'")
                print(f"    Value: {item.resolution.get('value', 'N/A')}")
                print(f"    Unit: {item.resolution.get('unit', 'N/A')}")
                if 'isoCurrency' in item.resolution:
                    print(f"    ISO: {item.resolution.get('isoCurrency', 'N/A')}")
        else:
            print("❌ No results found")

def test_fractional_words():
    """Test fractional words like 'half million'"""
    print("\n" + "=" * 70)
    print("Testing Fractional Words")
    print("=" * 70)
    
    test_cases = [
        "half million usd",
        "quarter million us dollars",
        "a quarter million us dollars",
        "three quarters billion us dollars",
        "It costs half million usd",
    ]
    
    for input_text in test_cases:
        print(f"\n{'='*70}")
        print(f"Input: '{input_text}'")
        print(f"{'='*70}")
        
        result = recognize_currency(input_text, Culture.English)
        
        if result:
            print(f"✅ Found {len(result)} result(s):")
            for idx, item in enumerate(result, 1):
                print(f"\n  Result #{idx}:")
                print(f"    Text: '{item.text}'")
                print(f"    Value: {item.resolution.get('value', 'N/A')}")
                print(f"    Unit: {item.resolution.get('unit', 'N/A')}")
        else:
            print("❌ No results found")

def test_no_space_patterns():
    """Test currency code without space"""
    print("\n" + "=" * 70)
    print("Testing Currency Code Without Space")
    print("=" * 70)
    
    test_cases = [
        "USD115",
        "USD115.5",
        "115USD",
        "115.5USD",
        "usd$ 15",
        "nzd$15",
    ]
    
    for input_text in test_cases:
        print(f"\n{'='*70}")
        print(f"Input: '{input_text}'")
        print(f"{'='*70}")
        
        result = recognize_currency(input_text, Culture.English)
        
        if result:
            print(f"✅ Found {len(result)} result(s):")
            for idx, item in enumerate(result, 1):
                print(f"\n  Result #{idx}:")
                print(f"    Text: '{item.text}'")
                print(f"    Value: {item.resolution.get('value', 'N/A')}")
                print(f"    Unit: {item.resolution.get('unit', 'N/A')}")
        else:
            print("❌ No results found")

def test_multiple_currencies():
    """Test multiple currencies in one expression"""
    print("\n" + "=" * 70)
    print("Testing Multiple Currencies in One Expression")
    print("=" * 70)
    
    test_cases = [
        "10 $ 30 $",
        "10 rmb 20 usd",
        "$ 20,000.00 $ 37,305.97 february expenses",
        "10 $ is not much, nor is 10 €",
    ]
    
    for input_text in test_cases:
        print(f"\n{'='*70}")
        print(f"Input: '{input_text}'")
        print(f"{'='*70}")
        
        result = recognize_currency(input_text, Culture.English)
        
        if result:
            print(f"✅ Found {len(result)} result(s):")
            for idx, item in enumerate(result, 1):
                print(f"\n  Result #{idx}:")
                print(f"    Text: '{item.text}'")
                print(f"    Value: {item.resolution.get('value', 'N/A')}")
                print(f"    Unit: {item.resolution.get('unit', 'N/A')}")
        else:
            print("❌ No results found")

def test_what_works():
    """Test patterns that SHOULD work"""
    print("\n" + "=" * 70)
    print("Testing Patterns That SHOULD Work")
    print("=" * 70)
    
    test_cases = [
        "$15.50",
        "15.50 dollars",
        "15 dollars",
        "100 USD",
        "75 million dollars",
        "1.5 billion euros",
    ]
    
    for input_text in test_cases:
        print(f"\n{'='*70}")
        print(f"Input: '{input_text}'")
        print(f"{'='*70}")
        
        result = recognize_currency(input_text, Culture.English)
        
        if result:
            print(f"✅ Found {len(result)} result(s):")
            for idx, item in enumerate(result, 1):
                print(f"\n  Result #{idx}:")
                print(f"    Text: '{item.text}'")
                print(f"    Value: {item.resolution.get('value', 'N/A')}")
                print(f"    Unit: {item.resolution.get('unit', 'N/A')}")
                if 'isoCurrency' in item.resolution:
                    print(f"    ISO: {item.resolution.get('isoCurrency', 'N/A')}")
        else:
            print("❌ No results found")

if __name__ == "__main__":
    test_compound_currency()
    test_iso_before_number()
    test_fractional_words()
    test_no_space_patterns()
    test_multiple_currencies()
    test_what_works()
    
    print("\n" + "=" * 70)
    print("TEST COMPLETE")
    print("=" * 70)
