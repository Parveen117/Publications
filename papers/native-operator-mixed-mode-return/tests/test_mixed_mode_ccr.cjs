'use strict';
/** Actual H2 high-linear mixed return, checked in the canonical RKF engine. */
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

// Unnormalized low/high cosine/sine modes. Five canonical pairs with
// [a,b]=[uc,pc]=[us,ps]=2i and [tc,rc]=[ts,rs]=i at hbar=1.
const xs=['a','uc','us','tc','ts'],ps=['b','pc','ps','rc','rs'];
const strengths=[2,2,2,1,1],tokens=xs.concat(ps),rules=[];
for(let i=0;i<5;i++)for(let j=0;j<5;j++){
  const rhs=[[ [xs[j],ps[i]],1 ]];
  if(i===j)rhs.push([[],new Cut(0,-strengths[i])]);
  rules.push({id:'px_'+i+'_'+j,lhs:[ps[i],xs[j]],rhs,source:'H68/H73 selected unnormalized CCR'});
}
for(let j=1;j<5;j++)for(let i=0;i<j;i++){
  rules.push({id:'xx_'+j+'_'+i,lhs:[xs[j],xs[i]],rhs:[[ [xs[i],xs[j]],1 ]],source:'H73 coordinate order'});
  rules.push({id:'pp_'+j+'_'+i,lhs:[ps[j],ps[i]],rhs:[[ [ps[i],ps[j]],1 ]],source:'H73 momentum order'});
}
const s=new Presentation({tokens,rules}),audit=s.audit();
assert.equal(audit.status,'CONFLUENT_BY_CHECKED_DIAMONDS');
assert.equal(audit.criticalPairs,120);
const g=Object.fromEntries(tokens.map(name=>[name,s.word([name])]));
assert.equal(daggerGate(s,g).status,'DAGGER_DESCENDS');
const xc=g.pc.scale(new Cut('1/2')).minus(g.rc);
const xsMode=g.ps.scale(new Cut('1/2')).minus(g.rs);
const ln=g.a.times(g.tc).scale(new Cut('1/4')).plus(g.b.times(xc));
const lm=g.a.times(g.ts).scale(new Cut('1/4')).plus(g.b.times(xsMode));
const expected=g.tc.times(xsMode).minus(xc.times(g.ts)).scale(new Cut(0,'1/2'));
const proof=proveEquality(bracket(ln,lm),expected);
assert.equal(proof.status,'EQUAL_IN_DECLARED_QUOTIENT');
assert(s.replay(proof.certificate));
assert(s.reduce(expected).normal.terms.size>0);

// Freeze a,b as scalar 1: c/s high modes commute and H72's fibre return is 0.
const frozenN=g.tc.scale(new Cut('1/4')).plus(xc);
const frozenM=g.ts.scale(new Cut('1/4')).plus(xsMode);
const frozen=proveEquality(bracket(frozenN,frozenM),s.zero());
assert.equal(frozen.status,'EQUAL_IN_DECLARED_QUOTIENT');
assert(s.replay(frozen.certificate));

console.log(JSON.stringify({
  status:'PASS_EXACT_MIXED_RETURN',
  pinned_engine:pin,
  critical_pairs:audit.criticalPairs,
  mixed_subexpression_commutator:'i/2*(tc*(ps/2-rs)-(pc/2-rc)*ts)',
  frozen_commutator:'0',
  proves_full_constraint_anomaly:false
}));
