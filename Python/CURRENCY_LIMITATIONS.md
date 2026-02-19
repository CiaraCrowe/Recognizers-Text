# Currency (amountOfMoney) Limitations in Python

## What DOESN'T Work for builtin:amountOfMoney in Python

Based on the test specifications, here are the known limitations and unsupported patterns for currency recognition in Python:

## 1. ISO Currency Code BEFORE Number ❌

**Pattern**: `USD 200`, `EUR 125`, `GBP 350`

```python
# ❌ NOT SUPPORTED in Python
"I would like to buy this item for USD 200"
"The price is EUR 125"
"It costs GBP 350"
```

**Works in**: .NET only
**Python Status**: `NotSupported`

---

## 2. Fractional Words (half, quarter) ❌

**Pattern**: `half million`, `quarter million`, `three quarters billion`

```python
# ❌ NOT SUPPORTED in Python
"It costs half million usd"
"It costs quarter million us dollars"
"It costs a quarter million us dollars"
"It costs three quarters billion us dollars"
```

**Works in**: .NET only
**Python Status**: `NotSupported`

---

## 3. Currency Code Without Space ❌

**Pattern**: `USD115`, `115USD`, `usd$15`

```python
# ❌ NOT SUPPORTED in Python
"USD115"
"USD115.5"
"115USD"
"115.5USD"
"usd$ 15"
"mxn$ 15"
"aud$ 15"
"cad$ 15"
"nzd$15"
```

**Works in**: .NET only
**Python Status**: `NotSupported`

---

## 4. Multiple Currencies in One Expression ❌

**Pattern**: Multiple currency amounts in sequence

```python
# ❌ NOT SUPPORTED in Python
"$ 20,000.00 $ 37,305.97 february expenses"
"10 $ is not much, nor is 10 €"
"Banknotes: 5 €, 10 €, 20 €, 50 €, 100 €, 200 €, 500 €"
"10 $ 30 $"
"10 $ 30 cent"
"10 rmb 20 usd"
"rmb 10 usd 20"
```

**Works in**: .NET only
**Python Status**: `NotSupported`

---

## 5. Currency with Scale Words (million, billion) After Code ❌

**Pattern**: `USD million`, `75 USD million`

```python
# ❌ NOT SUPPORTED in Python
"They lost 75 USD million in the past three years"
"The price starts at USD 22.5 million"
"They paid 75 USD million"
```

**Works in**: .NET only
**Python Status**: `NotSupported`

---

## 6. Compound Currency Expressions ❌

**Pattern**: `15 dollars 50`, `15 dollars and 50`

```python
# ❌ NOT SUPPORTED in Python
"it costs only 15 dollars and 15"
"it costs only 15 dollars 50"
"It costs 15 dollars 50"
"It costs 15 dollars and 50"
"The subscription will increase to 17 USD 25"
```

**Works in**: .NET only
**Python Status**: `NotSupported`

---

## 7. Bitcoin and Cryptocurrency ❌

**Pattern**: Bitcoin symbol, BTC, satoshis

```python
# ❌ NOT SUPPORTED in Python
"Supply limit: ₿21,000,000"
"He has lost a laptop containing 10000 bitcoins"
"each block mined is now 6.25 BTC"
"2 satoshis one day will be worth something"
```

**Works in**: .NET only
**Python Status**: `NotSupported`

---

## 8. Indian Numbering System ❌

**Pattern**: `12,34,567.89` (lakhs/crores format)

```python
# ❌ NOT SUPPORTED BY DESIGN in Python
"Am I eligible for a lone of 12,34,567.89 rupees"
```

**Works in**: .NET only
**Python Status**: `NotSupportedByDesign`
**Reason**: Indian numbering system uses different comma placement

---

## 9. Complex Mixed Patterns ❌

```python
# ❌ NOT SUPPORTED in Python
"1 $10 dollars bill"
"1 $ 10 dollars bill"
"10 turkish lira 11a"
"deposits: 10 turkish lira 1111-22223333-4444"
"we are giving away 3 USD50 Cards"
"The cost is 500 USD,100 times more than expected"
"One is required to pay three thousand dollars two hundred times"
"I counted the dollars thousand of times"
```

**Works in**: .NET only (some cases)
**Python Status**: `NotSupported`

---

## 10. Chinese Currency Compound Expressions ❌

**Pattern**: Multiple Chinese currency units in one expression

```python
# ❌ NOT SUPPORTED in Python (Chinese)
"这台电脑两美元又三美分"  # Two dollars and three cents
"这个手机壳五元三毛"      # Five yuan three mao
"这个手机壳花费你五美元和花费我三块"  # Multiple currency expressions
"50元6角三分"             # Yuan, jiao, fen compound
"人民币 50元"             # RMB prefix
"人民币 8千元"            # RMB with scale word
```

**Works in**: .NET only
**Python Status**: `NotSupported`

---

## What DOES Work in Python ✅

### Supported Patterns:

1. **Basic currency with symbol**:
   - `$100`, `€50`, `£30`, `¥1000`

2. **Number followed by currency word**:
   - `100 dollars`, `50 euros`, `30 pounds`

3. **Number followed by currency code (with space)**:
   - `100 USD`, `50 EUR`, `30 GBP`

4. **Currency symbol followed by number**:
   - `$ 100`, `€ 50`

5. **Scale words BEFORE currency**:
   - `75 million dollars`
   - `1.5 billion euros`

6. **Decimal amounts**:
   - `$12.50`, `100.99 euros`

7. **ISO currency codes (in resolution)**:
   - Extracts `isoCurrency` field (USD, EUR, GBP, etc.)

---

## Supported Cultures

- ✅ English (`en-us`)
- ✅ Chinese (`zh-cn`)
- ✅ Dutch (`nl-nl`)
- ✅ French (`fr-fr`)
- ✅ Portuguese (`pt-br`)
- ✅ Spanish (`es-es`, `es-mx`)
- ✅ Italian (`it-it`)
- ✅ German (`de-de`)

**Fallback**: Unsupported cultures fall back to English by default

---

## Summary

**Python's currency recognizer is more limited than .NET's implementation.**

The main limitations are:
1. ❌ No ISO code BEFORE number (`USD 200`)
2. ❌ No fractional words (`half million`)
3. ❌ No currency code without space (`USD115`)
4. ❌ No multiple currencies in one expression
5. ❌ No compound currency expressions (`15 dollars 50`)
6. ❌ No cryptocurrency support
7. ❌ No Indian numbering system

**Best Practice**: Use standard formats that work across all platforms:
- `$100` or `100 USD` (with space)
- `75 million dollars` (scale word before currency)
- Avoid compound expressions
