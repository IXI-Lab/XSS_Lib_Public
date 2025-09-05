# Research Project Template

A standardized template for organizing and managing research projects with best practices for reproducibility, collaboration, and documentation.

## 📋 Project Overview

This template provides a structured approach to organizing research projects, ensuring consistency across different research endeavors while maintaining reproducibility and collaboration standards.

## 🏗️ Project Structure

```
research-project-template/
├── data/               # Raw data files (not tracked in git)
├── src/               # Source code and modules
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

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Git
- Conda (recommended) or pip

### Installation

1. **Clone the template:**
   ```bash
   git clone <repository-url>
   cd research-project-template
   ```

2. **Set up the environment:**
   ```bash
   # Using conda (recommended)
   conda env create -f environment.yml
   conda activate research-project-template
   
   # Or using pip
   pip install -r requirements.txt
   ```

3. **Install the project package:**
   ```bash
   pip install -e .
   ```

4. **Verify installation:**
   ```bash
   python -c "import src; print('Installation successful!')"
   ```

## 📁 Directory Descriptions

### `/data`
- **Purpose:** Store raw data files
- **Content:** CSV files, databases, images, etc.
- **Git:** Not tracked (add to .gitignore)
- **Best Practices:** 
  - Include data loading scripts
  - Document data sources and formats
  - Use sample data for testing

### `/src`
- **Purpose:** Reusable Python modules and packages
- **Content:** Python modules, classes, functions
- **Git:** Tracked
- **Best Practices:**
  - Modular design
  - Clear documentation
  - Unit tests for each module

### `/results`
- **Purpose:** Generated outputs and results
- **Content:** Figures, tables, processed data, model outputs
- **Git:** Not tracked (add to .gitignore)
- **Best Practices:**
  - Include code to regenerate all results
  - Version control for important outputs
  - Clear naming conventions

### `/manuscript`
- **Purpose:** Research papers and reports
- **Content:** LaTeX files, Markdown, PDFs
- **Git:** Tracked (source files only)
- **Best Practices:**
  - Version control source files
  - Include bibliography files
  - Document writing process

### `/docs`
- **Purpose:** Project documentation
- **Content:** User guides, API documentation, tutorials
- **Git:** Tracked
- **Best Practices:**
  - Clear and comprehensive
  - Include examples
  - Keep up to date

### `/tests`
- **Purpose:** Unit tests and test data
- **Content:** Test files, test data, test configurations
- **Git:** Tracked
- **Best Practices:**
  - Comprehensive test coverage
  - Fast and reliable tests
  - Clear test documentation

### `/scripts`
- **Purpose:** Analysis scripts and notebooks
- **Content:** Jupyter notebooks, analysis scripts, data processing
- **Git:** Tracked
- **Best Practices:**
  - Clear execution order
  - Document dependencies
  - Include example outputs

## 🔧 Configuration

### Environment Management

The project uses conda for environment management. The `environment.yml` file specifies all dependencies:

```yaml
name: research-project-template
channels:
  - conda-forge
  - defaults
dependencies:
  - python=3.8
  - pandas
  - numpy
  - matplotlib
  - seaborn
  - jupyter
  - pytest
  - pip
  - pip:
    - package-name==version
```

### Package Installation

The project is set up as a Python package for easy importing:

```python
# From anywhere in the project
from src import module_name
from src.utils import helper_function
```

## 📊 Workflow

### Typical Research Workflow

1. **Data Collection:** Store raw data in `/data`
2. **Data Processing:** Create scripts in `/scripts` to process data
3. **Analysis:** Develop analysis modules in `/src`
4. **Results Generation:** Run analysis and save results to `/results`
5. **Documentation:** Write up findings in `/manuscript`
6. **Testing:** Ensure reproducibility with tests in `/tests`

### Version Control Workflow

1. **Feature Development:** Create feature branches for new work
2. **Testing:** Run tests before committing
3. **Documentation:** Update documentation with changes
4. **Review:** Use pull requests for code review
5. **Merge:** Merge approved changes to main branch

## 🧪 Testing

Run tests to ensure code quality and reproducibility:

```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_module.py
```

## 📝 Documentation

### Code Documentation

- Use docstrings for all functions and classes
- Follow Google or NumPy docstring conventions
- Include type hints where appropriate

### Project Documentation

- Keep README.md up to date
- Document major changes in CHANGELOG.md
- Include setup and usage instructions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Update documentation
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📚 Citation

If you use this template in your research, please cite it using the information in [CITATION.cff](CITATION.cff).

## 🆘 Support

For questions and support:
- Check the documentation in `/docs`
- Review existing issues
- Create a new issue with detailed information

## 🔄 Updates

This template is actively maintained. Check for updates regularly to incorporate new best practices and improvements.

---

**Happy Researching! 🎉**
