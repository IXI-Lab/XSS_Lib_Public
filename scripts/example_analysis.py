#!/usr/bin/env python3
"""
Example analysis script for the research project template.

This script demonstrates how to use the template structure and functions
to perform a complete analysis workflow.
"""

import sys
from pathlib import Path
import pandas as pd
import numpy as np

# Add the src directory to the path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from src.utils import (
    load_data, 
    save_data, 
    create_results_dir, 
    save_config, 
    load_config,
    setup_logging,
    print_summary_stats
)
from src.analysis import (
    perform_exploratory_analysis,
    perform_pca_analysis,
    perform_clustering_analysis,
    create_summary_report
)


def generate_sample_data(n_samples: int = 1000) -> pd.DataFrame:
    """
    Generate sample data for demonstration purposes.
    
    Parameters
    ----------
    n_samples : int
        Number of samples to generate
        
    Returns
    -------
    pd.DataFrame
        Generated sample data
    """
    np.random.seed(42)
    
    # Generate correlated features
    feature1 = np.random.normal(0, 1, n_samples)
    feature2 = 0.7 * feature1 + np.random.normal(0, 0.3, n_samples)
    feature3 = -0.5 * feature1 + np.random.normal(0, 0.5, n_samples)
    feature4 = np.random.normal(0, 1, n_samples)  # Independent feature
    
    # Create categorical feature
    categories = ['A', 'B', 'C']
    categorical_feature = np.random.choice(categories, n_samples)
    
    # Create target variable
    target = 2 * feature1 + 1.5 * feature2 - feature3 + np.random.normal(0, 0.1, n_samples)
    
    data = pd.DataFrame({
        'feature1': feature1,
        'feature2': feature2,
        'feature3': feature3,
        'feature4': feature4,
        'category': categorical_feature,
        'target': target
    })
    
    return data


def main():
    """Main analysis workflow."""
    print("Starting example analysis...")
    
    # Setup logging
    setup_logging(level="INFO")
    
    # Create results directory
    results_dir = create_results_dir()
    print(f"Results will be saved to: {results_dir}")
    
    # Generate or load data
    print("Generating sample data...")
    data = generate_sample_data(1000)
    
    # Save sample data
    data_file = results_dir / "sample_data.csv"
    save_data(data, data_file)
    print(f"Sample data saved to: {data_file}")
    
    # Print summary statistics
    print("\n" + "="*50)
    print("DATASET SUMMARY")
    print("="*50)
    print_summary_stats(data)
    
    # Configuration
    config = {
        'n_samples': 1000,
        'n_clusters': 3,
        'random_state': 42,
        'analysis_date': pd.Timestamp.now().isoformat()
    }
    
    # Save configuration
    config_file = results_dir / "analysis_config.json"
    save_config(config, config_file)
    print(f"\nConfiguration saved to: {config_file}")
    
    # Perform exploratory analysis
    print("\n" + "="*50)
    print("EXPLORATORY DATA ANALYSIS")
    print("="*50)
    eda_results = perform_exploratory_analysis(data, results_dir / "eda")
    print("Exploratory analysis completed.")
    
    # Perform PCA analysis
    print("\n" + "="*50)
    print("PRINCIPAL COMPONENT ANALYSIS")
    print("="*50)
    pca_results = perform_pca_analysis(data, n_components=4, output_dir=results_dir / "pca")
    print(f"PCA completed. Explained variance ratios: {pca_results['explained_variance_ratio']}")
    
    # Perform clustering analysis
    print("\n" + "="*50)
    print("CLUSTERING ANALYSIS")
    print("="*50)
    clustering_results = perform_clustering_analysis(
        data, 
        n_clusters=config['n_clusters'], 
        output_dir=results_dir / "clustering"
    )
    print(f"Clustering completed. Silhouette score: {clustering_results['silhouette_score']:.3f}")
    
    # Combine all results
    all_results = {
        'eda_results': eda_results,
        'pca_results': pca_results,
        'clustering_results': clustering_results
    }
    
    # Create summary report
    report_file = results_dir / "analysis_report.md"
    create_summary_report(data, all_results, report_file)
    print(f"\nSummary report saved to: {report_file}")
    
    print("\n" + "="*50)
    print("ANALYSIS COMPLETED SUCCESSFULLY!")
    print("="*50)
    print(f"All results saved to: {results_dir}")
    print("Check the generated files and plots for detailed results.")


if __name__ == "__main__":
    main()
