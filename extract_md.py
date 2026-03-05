import json

def extract_markdown(notebook_path, output_path):
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    markdown_content = []
    
    for i, cell in enumerate(nb['cells']):
        if cell['cell_type'] == 'markdown':
            source = ''.join(cell['source'])
            markdown_content.append(f"--- Cell {i} ---\n{source}\n")
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(markdown_content))

if __name__ == "__main__":
    extract_markdown(r"d:\IMD_Model\MASTER_PIPELINE.ipynb", r"d:\IMD_Model\notebook_markdown.txt")
