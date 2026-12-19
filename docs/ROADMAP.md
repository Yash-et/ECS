# Engineering Calculator Suite Roadmap

## Current Module Tracker - ECS v1.0

Implementation order:

- [x] 01 - Home (Initial implementation)
- [x] 02 - Scientific Calculator
- [x] 03 - Graphing Calculator
  - [x] Single-function plotting
  - [x] Multiple-function plotting (up to five functions)
  - [x] Interactive Plotly graph
  - [x] Add/remove function inputs
  - [x] Graph History integration
  - [x] Backend unit tests (21 passed)
  - [x] Manual functional testing
- [x] 04 - Matrix Calculator
  - [x] Matrix arithmetic
  - [x] Scalar multiplication
  - [x] Transpose
  - [x] Determinant and inverse
  - [x] Rank and LU decomposition
  - [x] Linear system solver
  - [x] Streamlit interface and manual testing
- [x] 04.1 - Symbolic Mathematics
  - [x] Parser and formatter
  - [x] Algebra operations
  - [x] Calculus operations
  - [x] Equation and system solvers
  - [x] Streamlit interface
- [x] 05 - Statistics
- [x] 06 - Finance
- [x] 07 - Programmer Calculator
- [x] 08 - Unit Converter
- [x] 09 - AI Assistant
- [x] 10 - History

## ECS v1.0 - Final Release Checklist

- [ ] Final Home page refresh
- [ ] Review README for current modules, installation and configuration
- [ ] Verify application startup and multipage navigation
- [ ] Perform final manual smoke testing
- [ ] Run full regression suite (302 passed)
- [ ] Verify clean Git working tree and pushed changes

### Current regression status

- [x] Graphing tests (21 passed)
- [x] History tests (10 passed)
- [x] AI Assistant and math router tests (46 passed)
- [x] Full project regression (302 passed)

## ✅ Milestone 1 - Foundation

- [x] Repository structure
- [x] Streamlit application
- [x] Multipage navigation
- [x] Theme configuration
- [x] Arithmetic engine
- [x] Unit tests
- [x] Scientific calculator prototype

---

## ✅ Milestone 2 - Scientific Engine

- [x] Expression parser
- [x] SymPy integration
- [x] Basic expression evaluation
- [x] Scientific keypad
- [x] Memory operations (M+, M-, MR, MC)
- [x] Precision selector
- [x] SQLite calculation history
- [x] Input validation
- [x] Scientific functions
- [x] Session state management
- [x] Unit tests

### Status

Stable - ECS v1.0
---

## ✅ Milestone 3 - Graphing Calculator v1.0

- [x] Plot a single function
- [x] Plot multiple functions simultaneously
- [x] Support up to five function inputs
- [x] Interactive graph rendering using Plotly
- [x] Zoom and pan
- [x] Expression validation and error handling
- [x] Graph History integration
- [x] Session-state management for function inputs
- [x] Backend unit tests (21 passed)
- [x] Manual functional testing
- [x] Full regression testing

### Status

Stable - ECS v1.0
---

## ✅ Milestone 4 - Symbolic Mathematics

- [x] Expression parser and formatter
- [x] Algebra operations (simplify, expand, factor)
- [x] Calculus operations (differentiate, integrate, limits)
- [x] Equation and system solvers
- [x] Taylor series
- [x] Streamlit interface
- [x] History integration
- [x] Backend tests and manual functional testing

---

## ✅ Milestone 5 - Matrix Calculator

- [x] Matrix arithmetic
- [x] Scalar multiplication
- [x] Transpose
- [x] Determinant and inverse
- [x] Rank and LU decomposition
- [x] Linear system solver
- [x] Streamlit interface and manual testing

Future enhancements:
- [ ] Eigenvalues and eigenvectors
- [ ] QR decomposition
- [ ] SVD decomposition

---

## ✅ Milestone 6 - Statistics

- [x] Descriptive statistics
- [x] Variance, quartiles and percentiles
- [x] Frequency distributions
- [x] Z-scores and outlier detection
- [x] Covariance and correlation
- [x] Linear regression
- [x] Streamlit interface and manual testing

---

## ✅ Milestone 7 - Finance

- [x] Simple and compound interest
- [x] EMI calculations
- [x] Present and future value
- [x] CAGR
- [x] Loan amortization
- [x] Streamlit interface and manual testing

Future enhancements:
- [ ] SIP calculator
- [ ] NPV and IRR

---

## ✅ Milestone 8 - Programmer Calculator

- [x] Number-base conversions
- [x] Bitwise operations
- [x] Bit-width handling
- [x] Signed and unsigned integers
- [x] IEEE-754 floating-point representation
- [x] Streamlit interface and manual testing

---

## ✅ Milestone 9 - AI Assistant

- [x] LLM provider abstraction
- [x] Assistant chat interface
- [x] Conversation handling
- [x] Mathematical response formatting
- [x] Error handling and configuration
- [x] History integration
- [x] Deterministic Symbolic Mathematics integration
- [x] Safe mathematical validation integration
- [x] Final integration regression testing

Future enhancements:
- [ ] OCR-based mathematical input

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

# ✅ Module Completed

## Scientific Calculator

Status: Stable

Version: v1.0

---
## Graphing Calculator

Status: Stable

Version: v1.0

Features:

- Single-function plotting
- Multiple simultaneous functions (up to five)
- Interactive Plotly graphs
- Zoom and pan
- Expression validation
- Graph History integration
- Session-state preservation
- Backend unit tests (21 passed)
- Full project regression (273 passed)
---

## Symbolic Mathematics - Sprint 1

- [x] Create symbolic mathematics package
- [x] Implement expression parser
- [x] Support implicit multiplication and exponent notation
- [x] Support mathematical constants
- [x] Implement string, pretty and LaTeX formatting
- [x] Add parser and formatter tests

### Completed
- [x] Algebra engine
- [x] Calculus engine
- [x] Equation solver
- [x] Streamlit interface
- [x] Comprehensive backend tests (27 passed)

## Symbolic Mathematics - Sprint 2
- [x] Implement algebra engine
- [x] Implement simplification, expansion and factorization
- [x] Implement collection and substitution
- [x] Implement differentiation and integration
- [x] Implement definite integrals and limits
- [x] Implement Taylor series
- [x] Implement equation and system solvers
- [x] Add algebra, calculus and equation tests
- [x] History integration

### Completed
- [x] Symbolic Mathematics Streamlit interface
- [x] Safe expression parsing and input validation
- [x] Error handling
- [x] Integration with calculator history
- [x] Module regression testing

### Symbolic Mathematics - Sprint 3: Streamlit Interface
- [x] Create independent symbolic package
- [x] Implement expression parser and formatter
- [x] Implement algebra engine
- [x] Implement calculus engine
- [x] Implement equation solver
- [x] Pass 27 backend tests
- [x] Create Streamlit interface
- [x] Test all operations through Streamlit
- [x] Safe input validation and error handling
- [x] Integrate symbolic calculations with history
- [x] Complete module regression testing (273 full-suite tests passed)

## Statistics - Module 05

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
- [x] History integration
## Finance Calculator - Module 06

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
- [x] History integration
## Programmer Calculator - Module 07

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
- [x] History integration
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
- [x] History integration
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
- [x] Integrate existing Symbolic Mathematics module for deterministic calculations
- [x] Perform final regression testing

### Safe Mathematical Expression Parser

- [x] AST-based expression evaluation
- [x] Whitelisted mathematical functions and constants
- [x] Implicit multiplication support
- [x] Numeric literal validation
- [x] Expression length, node and depth limits
- [x] Power and factorial limits
- [x] Unsafe Python expression rejection
- [x] Dedicated parser test suite
- [x] Integrate SafeExpressionParser into symbolic/parser.py
- [x] Regression testing across Algebra, Calculus and Equations
- [x] Integrate safe validation into AI Assistant