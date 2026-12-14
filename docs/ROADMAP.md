# Engineering Calculator Suite Roadmap


## Current Module Tracker — ECS v1.0

Implementation order:

- [x] 01 — Scientific Calculator
- [x] 02 — Graphing Calculator
- [ ] 04 — Matrix Calculator
  - [x] Matrix arithmetic
  - [x] Scalar multiplication
  - [x] Transpose
  - [x] Determinant
  - [x] Inverse
  - [x] Rank
  - [x] LU decomposition
  - [x] Linear system solver
  - [x] Backend unit tests (18 passed)
  - [x] Streamlit interface
  - [x] Manual functional testing
- [x] 04.1 — Symbolic Mathematics
- [ ] 05 — Statistics
- [ ] 06 — Finance
- [ ] 07 — Programmer Calculator
- [ ] 08 — Unit Converter
- [ ] 09 — AI Assistant
- [ ] 10 — History

## ✅ Milestone 1 - Foundation

- [x] Repository structure
- [x] Streamlit application
- [x] Multipage navigation
- [x] Theme configuration
- [x] Arithmetic engine
- [x] Unit tests
- [x] Scientific calculator prototype

---

## 🚧 Milestone 2 - Scientific Engine

- [x] Expression parser
- [x] SymPy integration
- [x] Basic expression evaluation
- [ ] Scientific keypad
- [ ] Memory operations
- [ ] Degree/Radian mode
- [ ] Calculation history
- [ ] Precision selector

---

## ⏳ Milestone 3 - Graphing

- [ ] Plot single function
- [ ] Plot multiple functions
- [ ] Zoom & pan
- [ ] Intersections
- [ ] Tangents
- [ ] Derivatives

---

## ⏳ Milestone 4 - Symbolic Mathematics

- [ ] Simplify
- [ ] Expand
- [ ] Factor
- [ ] Differentiate
- [ ] Integrate
- [ ] Solve equations

---

## ⏳ Milestone 5 - Matrix Module

- [ ] Matrix arithmetic
- [ ] Determinant
- [ ] Inverse
- [ ] Eigenvalues
- [ ] LU / QR / SVD

---

## ⏳ Milestone 6 - Statistics

- [ ] Descriptive statistics
- [ ] Correlation
- [ ] Regression
- [ ] Distribution plots

---

## ⏳ Milestone 7 - Finance

- [ ] EMI
- [ ] SIP
- [ ] NPV
- [ ] IRR

---

## ⏳ Milestone 8 - Programmer Calculator

- [ ] Base conversions
- [ ] Bitwise operations
- [ ] IEEE-754 viewer

---

## ⏳ Milestone 9 - AI Assistant

- [ ] Equation explanation
- [ ] OCR
- [ ] Natural language calculations

---
---

## 📌 Completed Milestone 2 (Scientific Engine v1)

### Completed

- Basic expression parser
- Symbol replacement (`×`, `÷`, `^`)
- SymPy integration
- Expression evaluation
- Scientific calculator page
- Unit tests
- Git integration
- Project roadmap

### Next Sprint

- Scientific keypad UI
- Degree/Radian mode
- Memory functions (M+, M-, MR, MC)
- Calculation history (SQLite)
- Precision selector
- Better exception handling
- Expression validation

---
---

## 🚧 Scientific Calculator v2

### Completed

- Interactive keypad
- Precision selector
- Session state management
- Scientific functions
- Expression editor
- Backspace
- Clear
- Unit tests

### Upcoming

- Memory functions
- Degree/Radian implementation
- Keyboard shortcuts
- Calculation history
- Expression validation
- Dark/Light theme switch

---

## ✅ Milestone 3 - Scientific Calculator v2

### Completed

- Expression parser
- Scientific evaluation engine
- Session state management
- Scientific keypad
- Precision selector
- Memory operations (M+, M-, MR, MC)
- SQLite calculation history
- CSV export
- Input validation
- Unit tests (11 passing)
- Scientific engine optimization

### Status

🟢 Stable

Ready for Scientific Calculator v3.

---
---

# ✅ Module Completed

## Scientific Calculator

Status: Stable

Version: v1.0

---

## Graphing Calculator

Status: Stable

Version: v1.0

Features

- Expression plotting
- Multiple functions
- Interactive graphs
- Themes
- CSV export
- Saved configurations
- Plot customization
- Unit tested

15 Tests Passing

---

## Symbolic Mathematics — Sprint 1

- [x] Create symbolic mathematics package
- [x] Implement expression parser
- [x] Support implicit multiplication and exponent notation
- [x] Support mathematical constants
- [x] Implement string, pretty and LaTeX formatting
- [x] Add parser and formatter tests

### Upcoming
- [ ] Algebra engine
- [ ] Calculus engine
- [ ] Equation solver
- [ ] Streamlit interface
- [ ] Comprehensive tests

## Symbolic Mathematics — Sprint 2
- [x] Implement algebra engine
- [x] Implement simplification, expansion and factorization
- [x] Implement collection and substitution
- [x] Implement differentiation and integration
- [x] Implement definite integrals and limits
- [x] Implement Taylor series
- [x] Implement equation and system solvers
- [x] Add algebra, calculus and equation tests

### Upcoming
- [ ] Symbolic Mathematics Streamlit interface
- [ ] Input validation and error handling
- [ ] Integration with calculator history
- [ ] Full module regression tests

### Symbolic Mathematics — Sprint 3: Streamlit Interface
- [x] Create independent symbolic package
- [x] Implement expression parser and formatter
- [x] Implement algebra engine
- [x] Implement calculus engine
- [x] Implement equation solver
- [x] Pass 27 backend tests
- [x] Create Streamlit interface
- [ ] Test all operations through Streamlit
- [ ] Improve input validation and error messages
- [ ] Integrate symbolic calculations with history
- [ ] Complete module regression testing

## Statistics — Module 05

### Sprint 1: Statistics Engine
- [x] Descriptive statistics
- [x] Population and sample variance
- [x] Quartiles and percentiles
- [x] Frequency distribution
- [x] Z-score calculation
- [x] IQR outlier detection
- [x] Covariance and correlation
- [x] Linear regression
- [x] Unit tests

### Sprint 2: Streamlit Interface
- [x] Descriptive statistics interface
- [x] Frequency distribution interface
- [x] Percentile and Z-score interface
- [x] Outlier detection interface
- [x] Correlation and regression interface
- [x] Manual UI testing
- [x] Full regression testing

## Finance Calculator — Module 06

### Sprint 1: Finance Engine
- [x] Simple interest
- [x] Compound interest
- [x] EMI calculation
- [x] Present value
- [x] Future value
- [x] CAGR
- [x] Loan amortization schedule
- [x] Unit tests (20 passed)

### Sprint 2: Streamlit Interface
- [x] Interest calculator interface
- [x] EMI calculator interface
- [x] Loan amortization schedule
- [x] CSV export
- [x] Investment calculator interface
- [x] Manual UI testing
- [x] Full regression testing

## Programmer Calculator — Module 07

### Sprint 1: Programmer Engine
- [x] Binary, octal, decimal and hexadecimal conversion
- [x] Convert input into all supported number systems
- [x] Bitwise AND, OR and XOR
- [x] Bitwise NOT
- [x] Left and right shift operations
- [x] 8-bit, 16-bit, 32-bit and 64-bit operations
- [x] Signed and unsigned result representation
- [x] IEEE-754 32-bit floating-point representation
- [x] IEEE-754 64-bit floating-point representation
- [x] Input validation and error handling
- [x] Unit tests (41 passed)

### Sprint 2: Streamlit Interface
- [x] Number system conversion interface
- [x] Bitwise calculator interface
- [x] Bit-width selection
- [x] IEEE-754 representation viewer
- [x] Sign, exponent and mantissa breakdown
- [x] Manual UI testing
- [x] Full regression testing (136 passed)


## Unit Converter - Module 08

### Sprint 1: Conversion Engine
- [x] Length conversion
- [x] Mass conversion
- [x] Temperature conversion
- [x] Area conversion
- [x] Volume conversion
- [x] Time conversion
- [x] Speed conversion
- [x] Pressure conversion
- [x] Energy conversion
- [x] Power conversion
- [x] Frequency conversion
- [x] Force conversion
- [x] Angle conversion
- [x] Convert to all supported units
- [x] Input validation and error handling
- [x] Unit tests (37 passed)

### Sprint 2: Streamlit Interface
- [x] Category selection
- [x] Source and target unit selection
- [x] Single conversion interface
- [x] Convert-to-all interface
- [x] Conversion result display
- [x] Manual UI testing
- [x] Full regression testing

### Module 09 - AI Assistant

- [x] Create provider abstraction for external LLM APIs
- [x] Implement OpenAI-compatible provider integration
- [x] Support Groq and OpenAI configuration through `.env`
- [x] Implement AssistantEngine for message handling
- [x] Add conversation history management
- [x] Integrate AI Assistant into Streamlit
- [x] Add chat history and clear conversation functionality
- [x] Add loading indicators and error handling
- [x] Improve mathematical response formatting and LaTeX rendering
- [x] Test mathematical, algebraic, calculus, and engineering prompts
- [x] Add unit tests for provider and assistant engine
- [ ] Integrate existing Symbolic Mathematics module for deterministic calculations
- [ ] Perform final regression testing

### Safe Mathematical Expression Parser

- [x] AST-based expression evaluation
- [x] Whitelisted mathematical functions and constants
- [x] Implicit multiplication support
- [x] Numeric literal validation
- [x] Expression length, node and depth limits
- [x] Power and factorial limits
- [x] Unsafe Python expression rejection
- [x] Dedicated parser test suite
- [ ] Integrate SafeExpressionParser into symbolic/parser.py
- [ ] Regression testing across Algebra, Calculus and Equations
- [ ] Integrate safe validation into AI Assistant