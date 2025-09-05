# Getting Started Guide

This guide will help you get started with the Research Project Template.

## Prerequisites

Before you begin, make sure you have the following installed:

- **Python 3.8 or higher**
- **Git** for version control
- **Conda** (recommended) or **pip** for package management

## Quick Setup

### 1. Clone the Template

```bash
git clone <repository-url>
cd research-project-template
```

### 2. Set Up the Environment

#### Using Conda (Recommended)

```bash
# Create and activate the conda environment
conda env create -f environment.yml
conda activate research-project-template
```

#### Using pip

```bash
# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Install the Project Package

```bash
# Install the project in editable mode
pip install -e .
```

### 4. Verify Installation

```bash
# Test the installation
python -c "import src; print('Installation successful!')"

# Run the example analysis
python scripts/example_analysis.py
```

## Project Structure Overview

```
research-project-template/
├── data/               # Raw data files (not tracked in git)
├── src/               # Source code and modules
│   ├── __init__.py
│   ├── utils.py       # Utility functions
│   └── analysis.py    # Analysis functions
├── results/           # Generated results, figures, and tables
├── manuscript/        # Research papers, reports, and documentation
├── docs/              # Project documentation
├── tests/             # Unit tests and test data
├── scripts/           # Analysis scripts and notebooks
├── .gitignore         # Git ignore rules
├── environment.yml    # Conda environment specification
├── requirements.txt   # Python dependencies
├── setup.py          # Package setup for local installation
├── LICENSE           # Project license
├── CITATION.cff      # Citation information
└── README.md         # This file
```

## Your First Analysis

### 1. Prepare Your Data

Place your raw data files in the `data/` directory. Supported formats include:
- CSV files (`.csv`)
- Excel files (`.xlsx`, `.xls`)
- JSON files (`.json`)
- Parquet files (`.parquet`)
- HDF5 files (`.h5`)

### 2. Create an Analysis Script

Create a new script in the `scripts/` directory. Here's a basic template:

```python
#!/usr/bin/env python3
"""
Your analysis script.
"""

import sys
from pathlib import Path
import pandas as pd

# Add the src directory to the path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from src.utils import load_data, save_data, create_results_dir
from src.analysis import perform_exploratory_analysis

def main():
    """Main analysis workflow."""
    # Load your data
    data = load_data("data/your_data.csv")
    
    # Create results directory
    results_dir = create_results_dir()
    
    # Perform analysis
    results = perform_exploratory_analysis(data, results_dir)
    
    # Save results
    save_data(data, results_dir / "processed_data.csv")
    
    print(f"Analysis completed. Results saved to: {results_dir}")

if __name__ == "__main__":
    main()
```

### 3. Run Your Analysis

```bash
python scripts/your_analysis.py
```

## Best Practices

### 1. Data Management

- **Raw Data**: Keep raw data in the `data/` directory
- **Processed Data**: Save processed data in `results/` with clear naming
- **Version Control**: Don't commit large data files to git
- **Documentation**: Document data sources and processing steps

### 2. Code Organization

- **Modular Design**: Break your code into reusable functions
- **Documentation**: Use docstrings for all functions and classes
- **Testing**: Write tests for your functions in the `tests/` directory
- **Configuration**: Use configuration files for parameters

### 3. Results Management

- **Reproducibility**: Ensure all results can be regenerated from code
- **Versioning**: Use timestamps in results directory names
- **Documentation**: Include README files in results directories
- **Backup**: Keep important results in version control

### 4. Collaboration

- **Branching**: Use feature branches for new work
- **Pull Requests**: Use pull requests for code review
- **Documentation**: Keep documentation up to date
- **Communication**: Use issues and discussions for questions

## Common Workflows

### Adding New Dependencies

1. **Update environment.yml** (for conda):
   ```yaml
   dependencies:
     - new_package>=1.0.0
   ```

2. **Update requirements.txt** (for pip):
   ```
   new_package>=1.0.0
   ```

3. **Update your environment**:
   ```bash
   conda env update -f environment.yml
   # or
   pip install -r requirements.txt
   ```

### Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_utils.py
```

### Creating Documentation

1. **Code Documentation**: Use docstrings following Google or NumPy conventions
2. **Project Documentation**: Update README.md and docs/
3. **API Documentation**: Use tools like Sphinx for detailed documentation

## Troubleshooting

### Common Issues

1. **Import Errors**: Make sure you've installed the package with `pip install -e .`
2. **Missing Dependencies**: Update your environment with the latest requirements
3. **Path Issues**: Use relative paths and the provided utility functions
4. **Version Conflicts**: Use virtual environments to isolate dependencies

### Getting Help

- Check the documentation in the `docs/` directory
- Review existing issues in the repository
- Create a new issue with detailed information about your problem

## Next Steps

1. **Customize the Template**: Modify the structure to fit your specific needs
2. **Add Your Data**: Place your research data in the appropriate directories
3. **Write Your Analysis**: Create scripts using the provided functions
4. **Document Your Work**: Keep detailed documentation of your process
5. **Share Your Results**: Use version control and collaboration features

## Contributing

If you find bugs or have suggestions for improvements:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Update documentation
6. Submit a pull request

Happy researching! 🎉
