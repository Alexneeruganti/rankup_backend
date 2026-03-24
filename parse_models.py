lines = open('output_models.txt', encoding='utf-16le').read().split('Testing model: ')
for block in lines[1:]:
    model_name = block.split('\n')[0].strip()
    status = next((l for l in block.split('\n') if 'ERROR:' in l or 'SUCCESS' in l), '')
    print(f"Model: {model_name} -> {status[:40]}")
