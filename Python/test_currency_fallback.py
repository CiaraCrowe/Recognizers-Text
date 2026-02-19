#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test to understand currency (amountOfMoney) fallback behavior
"""

from recognizers_text import Culture
from recognizers_number_with_unit import recognize_currency

def test_currency_with_fallback():
    """Test currency recognition with fallback_to_default_culture=True"""
    print("=" * 70)
    print("Testing Currency Recognition with Fallback")
    print("=" * 70)
    
    test_cases = [
        # English (supported)
        ("$100", Culture.English, "English - supported"),
        ("100 dollars", Culture.English, "English - supported"),
        ("€50", Culture.English, "English - Euro symbol"),
        
        # French (supported)
        ("100 $", Culture.French, "French - supported"),
        ("100 euros", Culture.French, "French - supported"),
        
        # Unsupported culture (should fallback to English)
        ("$100", "ar-SA", "Arabic - unsupported, should fallback"),
        ("100 dollars", "ar-SA", "Arabic - unsupported, should fallback"),
        
        # Japanese (not fully supported for currency)
        ("$100", Culture.Japanese, "Japanese - limited support"),
        ("100 dollars", Culture.Japanese, "Japanese - limited support"),
    ]
    
    for input_text, culture, description in test_cases:
        print(f"\n{'='*70}")
        print(f"Input: '{input_text}'")
        print(f"Culture: {culture}")
        print(f"Description: {description}")
        print(f"{'='*70}")
        
        try:
            # Test with fallback enabled (default)
            result_with_fallback = recognize_currency(
                input_text, 
                culture, 
                fallback_to_default_culture=True
            )
            
            if result_with_fallback:
                for item in result_with_fallback:
                    print(f"\n✅ WITH FALLBACK:")
                    print(f"   Text: {item.text}")
                    print(f"   Type: {item.type_name}")
                    print(f"   Value: {item.resolution.get('value', 'N/A')}")
                    print(f"   Unit: {item.resolution.get('unit', 'N/A')}")
                    if 'isoCurrency' in item.resolution:
                        print(f"   ISO Currency: {item.resolution.get('isoCurrency', 'N/A')}")
            else:
                print(f"\n⚠️  WITH FALLBACK: No results")
            
            # Test without fallback
            result_no_fallback = recognize_currency(
                input_text,
                culture,
                fallback_to_default_culture=False
            )
            
            if result_no_fallback:
                print(f"\n✅ WITHOUT FALLBACK: Found {len(result_no_fallback)} result(s)")
            else:
                print(f"\n❌ WITHOUT FALLBACK: No results (culture not supported)")
                
        except ValueError as e:
            print(f"\n❌ ERROR: {e}")

def test_iso_currency_codes():
    """Test ISO currency code extraction"""
    print("\n" + "=" * 70)
    print("Testing ISO Currency Code Extraction")
    print("=" * 70)
    
    test_cases = [
        ("$100", "Dollar sign"),
        ("100 USD", "USD code"),
        ("100 dollars", "Dollar word"),
        ("€50", "Euro symbol"),
        ("50 EUR", "EUR code"),
        ("50 euros", "Euro word"),
        ("£30", "Pound symbol"),
        ("30 GBP", "GBP code"),
        ("¥1000", "Yen symbol"),
        ("1000 JPY", "JPY code"),
        ("100 CAD", "Canadian dollar"),
        ("100 AUD", "Australian dollar"),
    ]
    
    for input_text, description in test_cases:
        result = recognize_currency(input_text, Culture.English)
        
        if result:
            item = result[0]
            iso = item.resolution.get('isoCurrency', 'N/A')
            unit = item.resolution.get('unit', 'N/A')
            value = item.resolution.get('value', 'N/A')
            
            print(f"\n{input_text:15} ({description:20}) → Value: {value:10} Unit: {unit:15} ISO: {iso}")
        else:
            print(f"\n{input_text:15} ({description:20}) → ❌ Not recognized")

def test_fallback_behavior():
    """Test what happens when culture is not supported"""
    print("\n" + "=" * 70)
    print("Fallback Behavior Test")
    print("=" * 70)
    
    unsupported_cultures = [
        "ar-SA",  # Arabic
        "he-IL",  # Hebrew
        "th-TH",  # Thai
        "vi-VN",  # Vietnamese
    ]
    
    test_input = "$100"
    
    for culture in unsupported_cultures:
        print(f"\n{'='*70}")
        print(f"Testing culture: {culture}")
        print(f"{'='*70}")
        
        # With fallback
        try:
            result_with = recognize_currency(test_input, culture, fallback_to_default_culture=True)
            if result_with:
                print(f"✅ WITH fallback: Recognized as {result_with[0].resolution.get('value')} {result_with[0].resolution.get('unit')}")
                print(f"   (Fell back to English)")
            else:
                print(f"⚠️  WITH fallback: No results")
        except Exception as e:
            print(f"❌ WITH fallback: Error - {e}")
        
        # Without fallback
        try:
            result_without = recognize_currency(test_input, culture, fallback_to_default_culture=False)
            if result_without:
                print(f"✅ WITHOUT fallback: Recognized")
            else:
                print(f"❌ WITHOUT fallback: No results")
        except ValueError as e:
            print(f"❌ WITHOUT fallback: ValueError - Culture not supported")
        except Exception as e:
            print(f"❌ WITHOUT fallback: Error - {e}")

if __name__ == "__main__":
    test_currency_with_fallback()
    test_iso_currency_codes()
    test_fallback_behavior()
    
    print("\n" + "=" * 70)
    print("KEY FINDINGS:")
    print("=" * 70)
    print("""
1. FALLBACK MECHANISM:
   - Default: fallback_to_default_culture=True
   - If a culture is not supported, it falls back to English (en-US)
   - This allows currency recognition to work for unsupported languages
   
2. ISO CURRENCY CODES:
   - The recognizer extracts ISO currency codes (USD, EUR, GBP, etc.)
   - Available in resolution['isoCurrency']
   - Helps disambiguate currency types (e.g., CAD vs USD)
   
3. SUPPORTED CULTURES:
   - English, Chinese, Dutch, French, Portuguese, Spanish, Italian, German
   - Other cultures will fallback to English if fallback is enabled
   
4. WORTH NOTING:
   - Fallback is ENABLED by default (fallback_to_default_culture=True)
   - This means unsupported languages will still recognize English currency patterns
   - To strictly enforce culture support, set fallback_to_default_culture=False
""")
    print("=" * 70)
