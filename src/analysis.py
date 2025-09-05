"""
Analysis functions for research projects.

This module contains common analysis functions that are useful across
different research projects.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Optional, Tuple, Union
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def perform_exploratory_analysis(data: pd.DataFrame, 
                                output_dir: Optional[Union[str, Path]] = None) -> Dict:
    """
    Perform exploratory data analysis.
    
    Parameters
    ----------
    data : pd.DataFrame
        Input data for analysis
    output_dir : str or Path, optional
        Directory to save plots and results
        
    Returns
    -------
    dict
        Dictionary containing analysis results
    """
    results = {}
    
    # Basic statistics
    results['shape'] = data.shape
    results['columns'] = list(data.columns)
    results['dtypes'] = data.dtypes.to_dict()
    results['missing_values'] = data.isnull().sum().to_dict()
    results['summary_stats'] = data.describe().to_dict()
    
    # Save results if output directory is provided
    if output_dir:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Save summary statistics
        summary_file = output_dir / "summary_statistics.csv"
        data.describe().to_csv(summary_file)
        
        # Create correlation plot
        if data.select_dtypes(include=[np.number]).shape[1] > 1:
            plt.figure(figsize=(10, 8))
            sns.heatmap(data.corr(), annot=True, cmap='coolwarm', center=0)
            plt.title('Correlation Matrix')
            plt.tight_layout()
            plt.savefig(output_dir / "correlation_matrix.png", dpi=300, bbox_inches='tight')
            plt.close()
        
        # Create distribution plots for numerical columns
        numerical_cols = data.select_dtypes(include=[np.number]).columns
        if len(numerical_cols) > 0:
            fig, axes = plt.subplots(2, 2, figsize=(15, 10))
            axes = axes.ravel()
            
            for i, col in enumerate(numerical_cols[:4]):  # Plot first 4 columns
                if i < len(axes):
                    sns.histplot(data[col], kde=True, ax=axes[i])
                    axes[i].set_title(f'Distribution of {col}')
            
            plt.tight_layout()
            plt.savefig(output_dir / "distributions.png", dpi=300, bbox_inches='tight')
            plt.close()
    
    return results


def perform_pca_analysis(data: pd.DataFrame, 
                        n_components: Optional[int] = None,
                        output_dir: Optional[Union[str, Path]] = None) -> Dict:
    """
    Perform Principal Component Analysis.
    
    Parameters
    ----------
    data : pd.DataFrame
        Input data for PCA
    n_components : int, optional
        Number of components to keep
    output_dir : str or Path, optional
        Directory to save plots and results
        
    Returns
    -------
    dict
        Dictionary containing PCA results
    """
    # Select numerical columns only
    numerical_data = data.select_dtypes(include=[np.number])
    
    if numerical_data.empty:
        raise ValueError("No numerical columns found in the data")
    
    # Handle missing values
    numerical_data = numerical_data.dropna()
    
    # Standardize the data
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(numerical_data)
    
    # Perform PCA
    if n_components is None:
        n_components = min(scaled_data.shape[0], scaled_data.shape[1])
    
    pca = PCA(n_components=n_components)
    pca_result = pca.fit_transform(scaled_data)
    
    # Calculate explained variance
    explained_variance_ratio = pca.explained_variance_ratio_
    cumulative_variance_ratio = np.cumsum(explained_variance_ratio)
    
    results = {
        'pca_result': pca_result,
        'explained_variance_ratio': explained_variance_ratio,
        'cumulative_variance_ratio': cumulative_variance_ratio,
        'components': pca.components_,
        'feature_names': numerical_data.columns.tolist(),
        'n_components': n_components
    }
    
    # Save results if output directory is provided
    if output_dir:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Plot explained variance
        plt.figure(figsize=(10, 6))
        plt.plot(range(1, len(explained_variance_ratio) + 1), 
                cumulative_variance_ratio, 'bo-')
        plt.xlabel('Number of Components')
        plt.ylabel('Cumulative Explained Variance Ratio')
        plt.title('PCA Explained Variance')
        plt.grid(True)
        plt.savefig(output_dir / "pca_explained_variance.png", dpi=300, bbox_inches='tight')
        plt.close()
        
        # Plot first two components
        plt.figure(figsize=(10, 8))
        plt.scatter(pca_result[:, 0], pca_result[:, 1], alpha=0.6)
        plt.xlabel(f'PC1 ({explained_variance_ratio[0]:.2%} variance)')
        plt.ylabel(f'PC2 ({explained_variance_ratio[1]:.2%} variance)')
        plt.title('PCA: First Two Components')
        plt.grid(True)
        plt.savefig(output_dir / "pca_components.png", dpi=300, bbox_inches='tight')
        plt.close()
        
        # Save component loadings
        loadings_df = pd.DataFrame(
            pca.components_.T,
            columns=[f'PC{i+1}' for i in range(n_components)],
            index=numerical_data.columns
        )
        loadings_df.to_csv(output_dir / "pca_loadings.csv")
    
    return results


def perform_clustering_analysis(data: pd.DataFrame,
                               n_clusters: int = 3,
                               output_dir: Optional[Union[str, Path]] = None) -> Dict:
    """
    Perform K-means clustering analysis.
    
    Parameters
    ----------
    data : pd.DataFrame
        Input data for clustering
    n_clusters : int
        Number of clusters
    output_dir : str or Path, optional
        Directory to save plots and results
        
    Returns
    -------
    dict
        Dictionary containing clustering results
    """
    # Select numerical columns only
    numerical_data = data.select_dtypes(include=[np.number])
    
    if numerical_data.empty:
        raise ValueError("No numerical columns found in the data")
    
    # Handle missing values
    numerical_data = numerical_data.dropna()
    
    # Standardize the data
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(numerical_data)
    
    # Perform K-means clustering
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    cluster_labels = kmeans.fit_predict(scaled_data)
    
    # Calculate silhouette score
    silhouette_avg = silhouette_score(scaled_data, cluster_labels)
    
    results = {
        'cluster_labels': cluster_labels,
        'cluster_centers': kmeans.cluster_centers_,
        'silhouette_score': silhouette_avg,
        'inertia': kmeans.inertia_,
        'n_clusters': n_clusters
    }
    
    # Save results if output directory is provided
    if output_dir:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Add cluster labels to data
        data_with_clusters = numerical_data.copy()
        data_with_clusters['cluster'] = cluster_labels
        
        # Save clustered data
        data_with_clusters.to_csv(output_dir / "clustered_data.csv", index=False)
        
        # Plot clusters (if we have at least 2 dimensions)
        if scaled_data.shape[1] >= 2:
            plt.figure(figsize=(10, 8))
            scatter = plt.scatter(scaled_data[:, 0], scaled_data[:, 1], 
                                c=cluster_labels, cmap='viridis', alpha=0.6)
            plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], 
                       c='red', marker='x', s=200, linewidths=3, label='Centroids')
            plt.xlabel('Feature 1')
            plt.ylabel('Feature 2')
            plt.title(f'K-means Clustering (n_clusters={n_clusters})')
            plt.legend()
            plt.colorbar(scatter)
            plt.savefig(output_dir / "clustering_results.png", dpi=300, bbox_inches='tight')
            plt.close()
        
        # Save cluster statistics
        cluster_stats = data_with_clusters.groupby('cluster').describe()
        cluster_stats.to_csv(output_dir / "cluster_statistics.csv")
    
    return results


def create_summary_report(data: pd.DataFrame,
                         analysis_results: Dict,
                         output_file: Union[str, Path]) -> None:
    """
    Create a summary report of the analysis.
    
    Parameters
    ----------
    data : pd.DataFrame
        Original data
    analysis_results : dict
        Results from various analyses
    output_file : str or Path
        Path to save the report
    """
    output_file = Path(output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_file, 'w') as f:
        f.write("# Analysis Summary Report\n\n")
        
        f.write("## Dataset Overview\n")
        f.write(f"- **Shape:** {data.shape}\n")
        f.write(f"- **Columns:** {list(data.columns)}\n")
        f.write(f"- **Missing Values:** {data.isnull().sum().sum()}\n\n")
        
        f.write("## Analysis Results\n")
        
        if 'pca_results' in analysis_results:
            pca_results = analysis_results['pca_results']
            f.write("### Principal Component Analysis\n")
            f.write(f"- **Number of Components:** {pca_results['n_components']}\n")
            f.write(f"- **Explained Variance (PC1):** {pca_results['explained_variance_ratio'][0]:.2%}\n")
            f.write(f"- **Explained Variance (PC2):** {pca_results['explained_variance_ratio'][1]:.2%}\n\n")
        
        if 'clustering_results' in analysis_results:
            clustering_results = analysis_results['clustering_results']
            f.write("### Clustering Analysis\n")
            f.write(f"- **Number of Clusters:** {clustering_results['n_clusters']}\n")
            f.write(f"- **Silhouette Score:** {clustering_results['silhouette_score']:.3f}\n")
            f.write(f"- **Inertia:** {clustering_results['inertia']:.3f}\n\n")
        
        f.write("## Recommendations\n")
        f.write("- Review the generated plots for insights\n")
        f.write("- Consider additional analyses based on domain knowledge\n")
        f.write("- Validate results with domain experts\n")
