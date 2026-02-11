import json
import pandas as pd
import sys
from IPython import get_ipython
from IPython.core.interactiveshell import InteractiveShell

# Read the notebook
with open('personality_prediction.ipynb', 'r', encoding='utf-8') as f:
    notebook = json.load(f)

# Create IPython shell
shell = InteractiveShell.instance()

# Execute all code cells
for i, cell in enumerate(notebook['cells']):
    if cell['cell_type'] == 'code':
        print(f"\n{'='*60}")
        print(f"Executing cell {i+1}...")
        print('='*60)
        try:
            code = ''.join(cell['source'])
            if code.strip():  # Only execute non-empty cells
                result = shell.run_cell(code)
                if result.error_in_exec:
                    print(f"Error in cell {i+1}: {result.error_in_exec}")
                    break
        except Exception as e:
            print(f"Exception in cell {i+1}: {e}")
            break

print("\n" + "="*60)
print("Notebook execution completed!")
print("="*60)

