import argparse,json
import numpy as np
from tangent_actor import load_checkpoint,evaluate,data_path

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--checkpoint',required=True);p.add_argument('--bank',default='test_bank_joint_concave_d100_tiny.npz');a=p.parse_args()
 problem,actor,payload=load_checkpoint(a.checkpoint)
 with np.load(data_path(a.bank),allow_pickle=False) as z:t,x=z['t'],z['x']
 if x.shape[1]!=problem.d:raise ValueError('Bank/checkpoint dimension mismatch')
 v,m=evaluate(problem,actor,t,x,paths=16,time_steps=8,path_chunk=4)
 print(json.dumps(dict(checkpoint_iteration=payload['iteration'],states=len(t),finite=bool(np.isfinite(v['mcv']).all()),mean_mcv=float(v['mcv'].mean()),metrics=m),indent=2))
