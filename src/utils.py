"""
Utility functions for research projects.

This module contains common utility functions that are useful across
different research projects.
"""

import os
import json
import pandas as pd
import numpy as np
from typing import Any, Dict, List, Optional, Union
from pathlib import Path


def load_data(file_path: Union[str, Path]) -> pd.DataFrame:
    """
    Load data from various file formats.
    
    Parameters
    ----------
    file_path : str or Path
        Path to the data file
        
    Returns
    -------
    pd.DataFrame
        Loaded data as a pandas DataFrame
        
    Raises
    ------
    FileNotFoundError
        If the file does not exist
    ValueError
        If the file format is not supported
    """
    file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    suffix = file_path.suffix.lower()
    
    if suffix == '.csv':
        return pd.read_csv(file_path)
    elif suffix in ['.xlsx', '.xls']:
        return pd.read_excel(file_path)
    elif suffix == '.json':
        return pd.read_json(file_path)
    elif suffix == '.parquet':
        return pd.read_parquet(file_path)
    elif suffix == '.h5':
        return pd.read_hdf(file_path)
    else:
        raise ValueError(f"Unsupported file format: {suffix}")


def save_data(data: pd.DataFrame, file_path: Union[str, Path], **kwargs) -> None:
    """
    Save data to various file formats.
    
    Parameters
    ----------
    data : pd.DataFrame
        Data to save
    file_path : str or Path
        Path where to save the data
    **kwargs
        Additional arguments passed to the save function
    """
    file_path = Path(file_path)
    suffix = file_path.suffix.lower()
    
    # Create directory if it doesn't exist
    file_path.parent.mkdir(parents=True, exist_ok=True)
    
    if suffix == '.csv':
        data.to_csv(file_path, index=False, **kwargs)
    elif suffix in ['.xlsx', '.xls']:
        data.to_excel(file_path, index=False, **kwargs)
    elif suffix == '.json':
        data.to_json(file_path, orient='records', **kwargs)
    elif suffix == '.parquet':
        data.to_parquet(file_path, index=False, **kwargs)
    elif suffix == '.h5':
        data.to_hdf(file_path, key='data', **kwargs)
    else:
        raise ValueError(f"Unsupported file format: {suffix}")


def create_results_dir(base_path: Union[str, Path] = "results") -> Path:
    """
    Create a results directory with timestamp.
    
    Parameters
    ----------
    base_path : str or Path, optional
        Base path for results directory
        
    Returns
    -------
    Path
        Path to the created results directory
    """
    from datetime import datetime
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    results_dir = Path(base_path) / f"results_{timestamp}"
    results_dir.mkdir(parents=True, exist_ok=True)
    
    return results_dir


def save_config(config: Dict[str, Any], file_path: Union[str, Path]) -> None:
    """
    Save configuration to JSON file.
    
    Parameters
    ----------
    config : dict
        Configuration dictionary
    file_path : str or Path
        Path where to save the configuration
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(file_path, 'w') as f:
        json.dump(config, f, indent=2, default=str)


def load_config(file_path: Union[str, Path]) -> Dict[str, Any]:
    """
    Load configuration from JSON file.
    
    Parameters
    ----------
    file_path : str or Path
        Path to the configuration file
        
    Returns
    -------
    dict
        Configuration dictionary
    """
    file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {file_path}")
    
    with open(file_path, 'r') as f:
        return json.load(f)


def setup_logging(log_file: Optional[Union[str, Path]] = None, 
                 level: str = "INFO") -> None:
    """
    Setup logging configuration.
    
    Parameters
    ----------
    log_file : str or Path, optional
        Path to log file. If None, logs only to console
    level : str
        Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    """
    import logging
    
    # Create logger
    logger = logging.getLogger()
    logger.setLevel(getattr(logging, level.upper()))
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Create console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # Create file handler if log_file is specified
    if log_file:
        log_file = Path(log_file)
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)


def print_summary_stats(data: pd.DataFrame) -> None:
    """
    Print summary statistics for a DataFrame.
    
    Parameters
    ----------
    data : pd.DataFrame
        Data to summarize
    """
    print("Dataset Summary:")
    print(f"Shape: {data.shape}")
    print(f"Columns: {list(data.columns)}")
    print("\nData Types:")
    print(data.dtypes)
    print("\nMissing Values:")
    print(data.isnull().sum())
    print("\nSummary Statistics:")
    print(data.describe())
