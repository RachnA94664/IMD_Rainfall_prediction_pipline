"""
Streamlined Pipeline Runner
===========================

Executes the MASTER_PIPELINE notebook programmatically with enhancements.

Usage:
    python run_pipeline.py
"""

import subprocess
import sys
import yaml
from pathlib import Path

print("="*80)
print("CLOUDBURST PREDICTION PIPELINE")
print("="*80)

# Load config
with open('config.yaml', 'r') as f:
    config = yaml.safe_load(f)

print(f"\nConfiguration:")
print(f"  - Data directory: {config['paths']['raw_data_dir']}")
print(f"  - Top stations to select: {config['selection']['top_n_stations']}")
print(f"  - Cloudburst threshold: {config['targets']['cloudburst']['threshold_mm']} mm")
print(f"  - Forecast horizon: {config['timeseries']['forecast_horizon']} hours")

print("\n" + "="*80)
print("EXECUTING PIPELINE")
print("="*80)

# Convert notebook to Python script and execute
try:
    # Convert notebook to Python
    print("\n[1/2] Converting notebook to executable script...")
    result = subprocess.run(
        ['jupyter', 'nbconvert', '--to', 'script', 'MASTER_PIPELINE.ipynb', '--output', 'temp_pipeline'],
        capture_output=True,
        text=True
    )
    
    if result.returncode != 0:
        print(f"Warning: nbconvert failed. Running notebook directly...")
        # Fallback: Execute notebook directly
        result = subprocess.run(
            ['jupyter', 'nbconvert', '--to', 'notebook', '--execute', 'MASTER_PIPELINE.ipynb', 
             '--output', 'MASTER_PIPELINE_executed.ipynb'],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("\n✓ Pipeline executed successfully via notebook!")
            print(f"\nResults:")
            print(f"  - Executed notebook: MASTER_PIPELINE_executed.ipynb")
            print(f"  - Outputs: outputs/")
            print(f"  - Figures: reports/figures/")
            print(f"  - Models: models/")
        else:
            print(f"\nError: {result.stderr}")
            sys.exit(1)
    else:
        # Execute the Python script
        print("\n[2/2] Executing pipeline...")
        result = subprocess.run(
            [sys.executable, 'temp_pipeline.py'],
            capture_output=False  # Show output in real-time
        )
        
        if result.returncode == 0:
            print("\n✓ Pipeline executed successfully!")
        else:
            print(f"\nError: Pipeline failed with exit code {result.returncode}")
            sys.exit(1)

        # [2.5/2] Fix Model Evaluation (Handle GRU/loading issues)
        print("\n[2.5/2] Running model evaluation fix...")
        subprocess.run([sys.executable, 'src/fix_model_evaluation.py'], capture_output=False)

        # [3/2] Generate Enhanced Report
        print("\n[3/2] Generating enhanced report...")
        result = subprocess.run(
            [sys.executable, 'src/report_generator.py'],
            capture_output=False
        )
        if result.returncode == 0:
            print("✓ Enhanced report generated successfully!")
        else:
            print("✗ Failed to generate enhanced report.")

except FileNotFoundError:
    print("\nError: jupyter not found. Please install: pip install jupyter nbconvert")
    print("\nAlternative: Open and run MASTER_PIPELINE.ipynb manually in Jupyter")
    sys.exit(1)

except Exception as e:
    print(f"\nError: {str(e)}")
    sys.exit(1)

print("\n" + "="*80)
print("PIPELINE COMPLETED")
print("="*80)
print("\nNext steps:")
print("  1. Check outputs/selected_stations.csv for selected stations")
print("  2. View reports/figures/ for visualizations")
print("  3. Check models/ for trained model files")
print("  4. Review outputs/pipeline.log for detailed logs")
