import json
from pathlib import Path
import ollama

DATA = Path('data')
PROMPTS = Path('prompts')
OUT = Path('outputs')
OUT.mkdir(exist_ok=True)
MODEL = 'qwen3:4b'

def run_pair(path):
    pair = json.loads(path.read_text(encoding='utf-8'))
    a = f"Title: {pair['paper_a']['title']}\nAbstract:\n{pair['paper_a_abstract']}"
    b = f"Title: {pair['paper_b']['title']}\nAbstract:\n{pair['paper_b_abstract']}"
    results = {}
    for strategy, prompt_file in [('zero_shot','zero_shot.txt'),('structured_comparison','structured_comparison.txt')]:
        template = (PROMPTS/prompt_file).read_text(encoding='utf-8')
        prompt = template.format(paper_a_text=a,paper_b_text=b,paper_a=a,paper_b=b)
        response = ollama.chat(model=MODEL,messages=[{'role':'user','content':prompt}],options={'temperature':0})
        results[strategy] = response['message']['content']
    (OUT/f"{pair['pair_id']}_results.json").write_text(json.dumps(results,indent=2,ensure_ascii=False),encoding='utf-8')
    print('Completed:', pair['pair_id'])

if __name__ == '__main__':
    for f in sorted(DATA.glob('pair*.json')):
        run_pair(f)
