# ECS - Engineering Calculator Suite

**ECS (Engineering Calculator Suite)** is a modular, Streamlit-based engineering and mathematics application that brings scientific computation, symbolic mathematics, graphing, statistics, finance, programming utilities, unit conversion, and AI-assisted problem solving into one interface.

## Features

ECS v1.0 includes ten functional modules:

| Module | Features |
|---|---|
| Scientific Calculator | Scientific expressions, mathematical functions, memory operations, precision control and calculation history |
| Graphing Calculator | Interactive Plotly graphs, multiple functions (up to five), zoom, pan and graph history |
| Matrix Calculator | Matrix arithmetic, determinant, inverse, rank, LU decomposition and linear systems |
| Symbolic Mathematics | Simplification, expansion, factorization, differentiation, integration, limits, Taylor series and equation solving |
| Statistics | Descriptive statistics, distributions, percentiles, Z-scores, outlier detection, correlation and regression |
| Finance | Interest, EMI, present/future value, CAGR and loan amortization |
| Programmer Calculator | Number-base conversion, bitwise operations, signed/unsigned integers and IEEE-754 representation |
| Unit Converter | Conversion across supported engineering and scientific unit categories |
| AI Assistant | LLM-powered assistance with deterministic symbolic mathematics integration and safe expression validation |
| History | Centralized calculation history and supported export functionality |

## Technology Stack

- Python
- Streamlit
- NumPy and Pandas
- SymPy
- SciPy
- Plotly
- SQLite
- OpenAI-compatible API integration
- Pytest

## Project Structure

```text
ECS/
├── assistant/       # AI assistant and provider integration
├── components/      # Shared UI components
├── config/          # Application configuration
├── converter/       # Unit conversion engine
├── core/            # Scientific calculator engine
├── database/        # Database functionality
├── docs/            # Project documentation and roadmap
├── finance/         # Finance calculations
├── graphing/        # Graphing engine
├── pages/           # Streamlit application pages
├── programmer/      # Programmer calculator
├── services/        # Shared application services
├── stats/           # Statistics engine
├── symbolic/        # Symbolic mathematics and safe parser
├── tests/           # Automated test suite
├── app.py           # Application entry point
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Yash-et/ECS.git
cd ECS
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local environment file:

```powershell
Copy-Item .env.example .env
```

Configure the required provider and API key in `.env`:

```env
AI_PROVIDER=groq

GROQ_API_KEY=
OPENAI_API_KEY=

AI_MODEL=
AI_BASE_URL=
```

Add the API key for your selected provider. Keep credentials private and never commit `.env`.

### 5. Run the application

```bash
streamlit run app.py
```

The application will be available at the local Streamlit URL displayed in the terminal.

## AI Assistant Architecture

The AI Assistant combines two approaches:

- **LLM-based assistance:** Handles general conversational, mathematical and engineering questions through the configured provider.
- **Deterministic symbolic computation:** Recognized mathematical commands are routed to the existing SymPy-based symbolic mathematics engine.

A safe mathematical expression parser validates supported expressions and rejects unsafe or excessive inputs before evaluation.

This separation helps keep supported symbolic calculations deterministic rather than relying on generated numerical answers.

## Testing

Run the complete test suite:

```bash
python -m pytest -v
```

**Latest verified project regression: 302 tests passed.**

## Documentation

See [`docs/ROADMAP.md`](docs/ROADMAP.md) for module implementation progress and the ECS v1.0 release checklist.

## Project Status

**Version:** ECS v1.0  
**Status:** Final release preparation

ECS v1.0 focuses on completing and integrating the ten core modules, maintaining modular architecture, validating mathematical inputs and providing a unified engineering calculator experience.

## Screenshots

### 1. Home

![ECS Homepage](https://github.com/user-attachments/assets/9bbf398e-7e95-4265-bc09-b18f099f96a0)

### 2. Scientific Calculator

![Scientific Calculator](https://github.com/user-attachments/assets/d39ad586-773d-4f1d-9481-5adde05f22a9)

### 3. Graphing Calculator

![Graphing Calculator](https://github.com/user-attachments/assets/a229af4c-4317-48fc-9a83-6c2362bfbc1c)

### 4. Matrix Calculator

![Matrix Calculator](https://github.com/user-attachments/assets/8892a62d-9aed-4f9c-a746-a84c3165d0e8)

### 5. Symbolic Mathematics

![Symbolic Mathematics](https://github.com/user-attachments/assets/654117eb-cdb3-4961-84ae-e7422d4ed36e)

### 6. Statistics

![Statistics Calculator](https://github.com/user-attachments/assets/8788286f-90ec-4e56-ae05-c91004727b6b)

### 7. Finance

![Finance Calculator](https://github.com/user-attachments/assets/a20a132f-08d1-48fa-8bb8-7cb2542637b7)

![Finance Calculator](https://github.com/user-attachments/assets/fbeb6e22-13f2-4a51-82ee-6a60a8280daa)


### 8. Programmer Calculator

![Programmer Calculator - Base Conversion](https://github.com/user-attachments/assets/1374575e-3bb2-4e60-a9f7-b186608f6027)

![Programmer Calculator - Bitwise Operations](https://github.com/user-attachments/assets/3918a0bc-14c8-468f-ba85-36119e2fa14b)

![Programmer Calculator - IEEE-754](https://github.com/user-attachments/assets/2eacf42a-a4e9-4661-86a1-ac2ee0883ac3)

### 9. Unit Converter

![Unit Converter - Length](https://github.com/user-attachments/assets/702a4266-ff55-4661-abf3-9123e3626d45)

![Unit Converter - Speed](https://github.com/user-attachments/assets/1d6a7a13-838d-4e90-b122-667581065df1)

![Unit Converter - Temperature](https://github.com/user-attachments/assets/1f3916e5-3e00-45b1-a8d9-d64c23ef0e57)

### 10. AI Assistant

![AI Assistant - Test 1](https://github.com/user-attachments/assets/5e190567-bb0f-4ec5-818b-fb755bb164d7)

![AI Assistant - Test 2](https://github.com/user-attachments/assets/40527687-4050-4f68-8391-8e619757a79c)

### 11. History

![Calculation History](https://github.com/user-attachments/assets/60969836-5dea-4c12-a62d-3d9922ed344c)

## Project Status

**Version:** ECS v1.0

**Status:** Final release preparation

## Documentation

[[Roadmap link](https://github.com/Yash-et/ECS/blob/main/docs/ROADMAP.md)]
