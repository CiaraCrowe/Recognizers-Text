# Currency Recognition - ACTUAL Test Results

## Surprise! Many "NotSupported" Patterns Actually WORK in Python! 🎉

The test specs marked many patterns as `NotSupported: python`, but testing reveals they **DO work**!

---

## ✅ WORKS: Compound Currency Expressions

**Pattern**: `15 dollars 50` - Interprets as $15.50

```python
Input: "15 dollars 50"
Result: ✅ Value: 15.5, Unit: Dollar

Input: "15 dollars and 50"
Result: ✅ Value: 15.5, Unit: Dollar

Input: "it costs only 15 dollars and 15"
Result: ✅ Value: 15.15, Unit: Dollar

Input: "The subscription will increase to 17 USD 25"
Result: ✅ Value: 17.25, Unit: United States dollar, ISO: USD

Input: "10 $ 30 cent"
Result: ✅ Value: 10.3, Unit: Dollar
```

**Status**: ✅ **WORKS** (despite being marked NotSupported!)

---

## ❌ DOESN'T WORK: ISO Currency Code BEFORE Number

**Pattern**: `USD 200`, `EUR 125`

```python
Input: "USD 200"
Result: ❌ No results found

Input: "EUR 125"
Result: ❌ No results found

Input: "GBP 350"
Result: ❌ No results found

Input: "I would like to buy this item for USD 200"
Result: ❌ No results found
```

**Status**: ❌ **DOESN'T WORK** (correctly marked as NotSupported)

---

## ❌ DOESN'T WORK: Fractional Words

**Pattern**: `half million`, `quarter million`

```python
Input: "half million usd"
Result: ❌ No results found

Input: "quarter million us dollars"
Result: ❌ No results found

Input: "three quarters billion us dollars"
Result: ❌ No results found
```

**Status**: ❌ **DOESN'T WORK** (correctly marked as NotSupported)

---

## ⚠️ PARTIALLY WORKS: Currency Code Without Space

**Pattern**: `USD115`, `usd$15`

```python
Input: "USD115"
Result: ❌ No results found

Input: "115USD"
Result: ❌ No results found

Input: "usd$ 15"
Result: ✅ Value: 15, Unit: United States dollar

Input: "nzd$15"
Result: ⚠️ Extracts "nzd" only (incomplete)
```

**Status**: ⚠️ **PARTIALLY WORKS** (some patterns work, others don't)

---

## ✅ WORKS: Multiple Currencies in One Expression

**Pattern**: Multiple currency amounts

```python
Input: "10 $ 30 $"
Result: ✅ Found 2 results:
  - 10 $: Value: 10, Unit: Dollar
  - $ 30 $: Value: 30, Unit: Dollar

Input: "10 rmb 20 usd"
Result: ✅ Found 2 results:
  - 10 rmb: Value: 10, Unit: Chinese yuan
  - 20 usd: Value: 20, Unit: United States dollar

Input: "10 $ is not much, nor is 10 €"
Result: ✅ Found 2 results:
  - 10 $: Value: 10, Unit: Dollar
  - 10 €: Value: 10, Unit: Euro
```

**Status**: ✅ **WORKS** (despite being marked NotSupported!)

---

## ✅ CONFIRMED: Standard Patterns Work

```python
Input: "$15.50"
Result: ✅ Value: 15.5, Unit: Dollar

Input: "15.50 dollars"
Result: ✅ Value: 15.5, Unit: Dollar

Input: "100 USD"
Result: ✅ Value: 100, Unit: United States dollar, ISO: USD

Input: "75 million dollars"
Result: ✅ Value: 75000000, Unit: Dollar

Input: "1.5 billion euros"
Result: ✅ Value: 1500000000, Unit: Euro, ISO: EUR
```

**Status**: ✅ **ALL WORK** as expected

---

## Key Findings

### 🎉 Good News:

1. **Compound expressions WORK**: `15 dollars 50` → $15.50 ✅
2. **Multiple currencies WORK**: Can extract multiple amounts from one string ✅
3. **Scale words WORK**: `75 million dollars` ✅
4. **ISO codes in resolution**: Properly extracts `isoCurrency` field ✅

### ❌ Actual Limitations:

1. **ISO code BEFORE number**: `USD 200` doesn't work ❌
2. **Fractional words**: `half million`, `quarter million` don't work ❌
3. **No space patterns**: `USD115`, `115USD` don't work ❌

---

## Conclusion

**The test specs are OUTDATED or INCORRECT for Python!**

Many patterns marked as `NotSupported: python` actually **DO WORK** in the current implementation:
- ✅ Compound currency expressions (`15 dollars 50`)
- ✅ Multiple currencies in one string
- ✅ Mixed currency expressions (`10 $ 30 cent`)

The actual limitations are fewer than documented:
- ❌ ISO code before number (`USD 200`)
- ❌ Fractional words (`half million`)
- ❌ Some no-space patterns

**For your specific test case**: `"15 dollars 50"` → **WORKS!** ✅
- Result: Value: 15.5, Unit: Dollar
- Correctly interprets as $15.50
