"""Check saved aggregates; this does not rerun the original experiments."""
from pathlib import Path
import csv,json
ROOT=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((ROOT/'projects/import-freight/results/fixed_basket.csv').open()))
for year,expected in [(2019,4.50),(2022,8.62),(2024,5.89)]:
    row=next(r for r in rows if int(r.get('fech_year',r.get('year')))==year)
    value=round(float(row['fixed_basket_burden'])*100,2)
    assert value==expected,(year,value)
    print(f'{year}: fixed-basket freight-to-FOB ratio {value:.2f}%')
rows=list(csv.DictReader((ROOT/'projects/bullwhip-breaker/results/normal-demand-comparison.csv').open()))
assert len(rows)==3
for policy,cost,fill in [('base_stock',552.72,80.45),('dqn',1037.86,85.35),('q_learning',1165.09,70.79)]:
    row=next(r for r in rows if r['policy']==policy)
    assert row['scenario']=='normal'
    assert round(float(row['total_cost_mean']),2)==cost
    assert round(float(row['fill_rate_mean'])*100,2)==fill
    assert int(row['n_episodes'])==5*int(row['n_models'])
    print(f'{policy}: mean cost {cost:.2f}, fill rate {fill:.2f}%')
record=json.loads((ROOT/'projects/devaccess/results/development-evaluation.json').read_text())
for name in ['single_questions','conversations','conversation_turns']:
    v=record[name];assert 0<=v['successes']<=v['n']
    print(f"{name}: {v['successes']}/{v['n']} ({v['successes']/v['n']:.1%})")
print('Saved-result checks passed. No original experiment was rerun.')
