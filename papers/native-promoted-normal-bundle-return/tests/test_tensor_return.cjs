'use strict';
/** Exact tensor-CCR identity in the pinned canonical RKF operator compiler. */
const assert=require('node:assert/strict');
const path=require('node:path');
const {execFileSync}=require('node:child_process');
if(!process.argv[2])throw new Error('Pass pinned RKF checkout');
const root=path.resolve(process.argv[2]);
const pin='c5cb1b066c82067f6817f60ece9d7deb57af5487';
assert.equal(execFileSync('git',['-C',root,'rev-parse','HEAD'],{encoding:'utf8'}).trim(),pin);
const {Presentation,bracket,daggerGate,proveEquality}=
  require(path.join(root,'operator_foundation/core/paninian_operator.cjs'));
const {Cut}=require(path.join(root,'operator_foundation/core/native_operator.cjs'));

// Low (a,b) and high (t,r) canonical pairs; all cross-block brackets zero.
const xs=['a','t'],ps=['b','r'],strengths=[2,1],rules=[];
for(let i=0;i<2;i++)for(let j=0;j<2;j++){
  const rhs=[[[xs[j],ps[i]],1]];
  if(i===j)rhs.push([[],new Cut(0,-strengths[i])]);
  rules.push({id:'px_'+i+'_'+j,lhs:[ps[i],xs[j]],rhs,source:'H68 low/high CCR'});
}
rules.push({id:'xx',lhs:['t','a'],rhs:[[['a','t'],1]],source:'tensor block'});
rules.push({id:'pp',lhs:['r','b'],rhs:[[['b','r'],1]],source:'tensor block'});
const s=new Presentation({tokens:['a','t','b','r'],rules});
const audit=s.audit();
assert.equal(audit.status,'CONFLUENT_BY_CHECKED_DIAMONDS');
const g=Object.fromEntries(['a','t','b','r'].map(x=>[x,s.word([x])]));
assert.equal(daggerGate(s,g).status,'DAGGER_DESCENDS');
const half=new Cut('1/2');
const highReturn=g.a.times(g.b).plus(g.b.times(g.a))
  .times(bracket(g.t,g.r)).scale(half);
const mixedReturn=bracket(g.a,g.b)
  .times(g.t.times(g.r).plus(g.r.times(g.t))).scale(half);
const both=highReturn.plus(mixedReturn);
const proof=proveEquality(bracket(g.a.times(g.t),g.b.times(g.r)),both);
assert.equal(proof.status,'EQUAL_IN_DECLARED_QUOTIENT');
assert(s.replay(proof.certificate));
assert(s.reduce(highReturn).normal.terms.size>0);
assert(s.reduce(mixedReturn).normal.terms.size>0);
// In this fixture [a,b]=2i and [t,r]=i: both channels survive.
const normalized=s.word(['a','b']).scale(new Cut(0,1))
  .plus(s.word(['t','r']).scale(new Cut(0,2))).plus(s.one().scale(new Cut(2)));
const check=proveEquality(both,normalized);
assert.equal(check.status,'EQUAL_IN_DECLARED_QUOTIENT');
assert(s.replay(check.certificate));
console.log(JSON.stringify({
  status:'PASS_EXACT_TENSOR_RETURN',
  pinned_engine:pin,
  critical_pairs:audit.criticalPairs,
  high_and_low_channels:'nonzero',
  proves_full_constraint_closure:false
}));
