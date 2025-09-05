"""
Unit tests for the utils module.
"""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import tempfile
import os

from src.utils import (
    load_data, 
    save_data, 
    create_results_dir, 
    save_config, 
    load_config,
    print_summary_stats
)


class TestUtils:
    """Test class for utility functions."""
    
    def setup_method(self):
        """Set up test data."""
        self.test_data = pd.DataFrame({
            'A': [1, 2, 3, 4, 5],
            'B': ['a', 'b', 'c', 'd', 'e'],
            'C': [1.1, 2.2, 3.3, 4.4, 5.5]
        })
        
        self.test_config = {
            'param1': 10,
            'param2': 'test',
            'param3': [1, 2, 3]
        }
    
    def test_load_data_csv(self):
        """Test loading CSV data."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            self.test_data.to_csv(f.name, index=False)
            loaded_data = load_data(f.name)
            pd.testing.assert_frame_equal(self.test_data, loaded_data)
            os.unlink(f.name)
    
    def test_save_data_csv(self):
        """Test saving data to CSV."""
        with tempfile.NamedTemporaryFile(suffix='.csv', delete=False) as f:
            save_data(self.test_data, f.name)
            loaded_data = pd.read_csv(f.name)
            pd.testing.assert_frame_equal(self.test_data, loaded_data)
            os.unlink(f.name)
    
    def test_load_data_nonexistent_file(self):
        """Test loading non-existent file."""
        with pytest.raises(FileNotFoundError):
            load_data('nonexistent_file.csv')
    
    def test_save_data_unsupported_format(self):
        """Test saving data with unsupported format."""
        with pytest.raises(ValueError):
            save_data(self.test_data, 'test.unsupported')
    
    def test_create_results_dir(self):
        """Test creating results directory."""
        with tempfile.TemporaryDirectory() as temp_dir:
            results_dir = create_results_dir(temp_dir)
            assert results_dir.exists()
            assert results_dir.is_dir()
            assert 'results_' in results_dir.name
    
    def test_save_and_load_config(self):
        """Test saving and loading configuration."""
        with tempfile.NamedTemporaryFile(suffix='.json', delete=False) as f:
            save_config(self.test_config, f.name)
            loaded_config = load_config(f.name)
            assert loaded_config == self.test_config
            os.unlink(f.name)
    
    def test_load_config_nonexistent_file(self):
        """Test loading non-existent configuration file."""
        with pytest.raises(FileNotFoundError):
            load_config('nonexistent_config.json')
    
    def test_print_summary_stats(self, capsys):
        """Test printing summary statistics."""
        print_summary_stats(self.test_data)
        captured = capsys.readouterr()
        assert "Dataset Summary:" in captured.out
        assert "Shape: (5, 3)" in captured.out
        assert "Columns: ['A', 'B', 'C']" in captured.out


if __name__ == "__main__":
    pytest.main([__file__])
