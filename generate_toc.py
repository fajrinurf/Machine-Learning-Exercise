import os
import yaml

def generate_toc():
    toc = {
        'format': 'jb-book',
        'root': 'README',
        'parts': []
    }

    weeks = [d for d in os.listdir('.') if os.path.isdir(d) and d.startswith('Week')]
    weeks.sort()

    for week in weeks:
        part = {
            'caption': week,
            'chapters': []
        }

        # Walk through the week directory
        for root, dirs, files in os.walk(week):
            # Sort files and dirs to ensure consistent order
            dirs.sort()
            files.sort()

            for file in files:
                if file.endswith('.ipynb') and '.ipynb_checkpoints' not in root:
                    file_path = os.path.join(root, file)
                    part['chapters'].append({'file': file_path})

        if part['chapters']:
            toc['parts'].append(part)

    # Add Final Exam if it exists
    if os.path.isdir('Final Exam'):
        part = {
            'caption': 'Final Exam',
            'chapters': []
        }
        for root, dirs, files in os.walk('Final Exam'):
            dirs.sort()
            files.sort()
            for file in files:
                if file.endswith('.ipynb') and '.ipynb_checkpoints' not in root:
                    file_path = os.path.join(root, file)
                    part['chapters'].append({'file': file_path})
        if part['chapters']:
            toc['parts'].append(part)

    with open('_toc.yml', 'w') as f:
        yaml.dump(toc, f, sort_keys=False)

if __name__ == '__main__':
    generate_toc()
