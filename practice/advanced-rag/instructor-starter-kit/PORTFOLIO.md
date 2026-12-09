# My Safety AI Assistant

## Project Overview

An educational AI assistant prototype for industrial safety information.

This project demonstrates a React-based user interface connected to a backend API. It provides a question-and-answer interface and displays source candidates returned by the API.

## Personalization

- **Application title:** My Safety AI Assistant
- **Background color:** `#eff6ff`
- **Frontend:** React 19
- **Build tool:** Vite 6
- **Backend:** Python API

## Implemented Features

### 1. Question Interface
- Text-based question input
- MOCK and LIVE mode selection
- API response status display

### 2. Source Candidate Display
- Displays source names returned by the API.
- Displays page numbers when available.
- Shows a fallback message when no source candidates are returned.
- Preserves the original JSON response for inspection.

### 3. Safety Notice
- Maintains the educational pilot disclaimer.
- Does not replace actual safety judgment or official regulations.

## Verification Results

### MOCK API Test

| Item | Result |
|---|---|
| HTTP status | 200 |
| Mode | MOCK |
| Route | prevention |
| Answer | Abstained due to insufficient verified evidence |
| Sources | Empty array (`[]`) |
| Embedding calls | 0 |
| LLM calls | 0 |

### Frontend Build

- Command: `npm.cmd run build`
- Result: SUCCESS
- Modules transformed: 23
- Build output: `dist/`

## Limitations

- MOCK results do not demonstrate actual retrieval quality.
- Empty source candidates are displayed explicitly.
- Source candidate display does not constitute verified citations.
- LIVE evaluation must be performed separately under the approved evaluation and data-handling scope.

## Project Scope

This is an educational proof of concept (PoC). It is not a certified industrial safety decision system and must not be used as a substitute for official safety regulations or professional judgment.