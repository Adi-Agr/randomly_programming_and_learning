# Randomly Programming and Learning 🚀

A playground repository for building random projects, experimenting with new technologies, and learning by doing!

## About

This repo is a collection of experimental projects, prototypes, and learning exercises. The goal is to explore different areas of software development without constraints—from web apps to data science, from CLI tools to APIs, and everything in between.

## Tech Stack

This project is set up with a comprehensive set of modern Python tools and libraries:

### Web Development
- **requests, httpx** - HTTP clients for making API calls
- **fastapi, uvicorn** - Modern web framework and ASGI server

### Data Science & Visualization
- **pandas, numpy** - Data manipulation and numerical computing
- **matplotlib, seaborn** - Data visualization libraries

### General Utilities
- **pillow** - Image processing
- **python-dotenv** - Environment variable management
- **pydantic** - Data validation and settings management
- **rich** - Beautiful terminal output
- **typer** - CLI application framework

### Development Tools
- **pytest, pytest-cov** - Testing and coverage
- **black, ruff** - Code formatting and linting
- **ipython, jupyter** - Interactive development and notebooks

## Getting Started

### Prerequisites
- Python 3.9 or higher
- macOS, Linux, or Windows with a Unix-like shell

### Installation Steps

1. **Clone the repository:**
```bash
git clone https://github.com/Adi-Agr/randomly_programming_and_learning.git
cd randomly_programming_and_learning
```

2. **Install uv (if not already installed):**
   
   uv is a blazingly fast Python package installer and resolver:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

3. **Create a virtual environment with uv:**
```bash
uv venv
```

   This will create a `.venv/` directory with an isolated Python environment.

4. **Activate the virtual environment:**

   **On macOS/Linux:**
```bash
source .venv/bin/activate
```

   **On Windows:**
```bash
.venv\Scripts\activate
```

5. **Install project dependencies:**
```bash
uv pip install -e .
```

   Or install all dependencies directly:
```bash
uv add requests httpx fastapi uvicorn pandas numpy matplotlib seaborn pillow python-dotenv pydantic rich typer pytest pytest-cov black ruff ipython jupyter
```

6. **Start experimenting!**

   You're now ready to start building and learning. Create scripts in the repo, use Jupyter notebooks, or build full applications.

## Project Structure

```
.
├── main.py           # Main entry point
├── pyproject.toml    # Project dependencies and configuration
├── .venv/            # Virtual environment (managed by uv)
└── README.md         # This file
```

## Philosophy

**Learn by building. Build by learning.**

This repo embraces experimentation and exploration. Not everything here needs to be perfect or production-ready. The focus is on learning, trying new things, and having fun with code.

---

*Built with [uv](https://github.com/astral-sh/uv) for fast and reliable Python package management.*
