'use strict';
/** Exact, source-pinned Pāṇinian CCR/return control; not a gravity engine copy. */
const assert = require('node:assert/strict');
const path = require('node:path');
const {execFileSync} = require('node:child_process');

if (!process.argv[2]) throw new Error('Pass the pinned RKF checkout root');
const root = path.resolve(process.argv[2]);
const sourcePin = 'c5cb1b066c82067f6817f60ece9d7deb57af5487';
assert.equal(execFileSync('git',['-C',root,'rev-parse','HEAD'],{encoding:'utf8'}).trim(),sourcePin);
const {Presentation, bracket, daggerGate, proveEquality} =
  require(path.join(root, 'operator_foundation/core/paninian_operator.cjs'));
const {Cut} = require(path.join(root, 'operator_foundation/core/native_operator.cjs'));

// At the H70 top witness, high modes have {t_c,r_c}={t_s,r_s}=1.
// The compiler uses exact hbar=1, kappa_g=1, ell^2=1; the theorem restores ell.
const tokens = ['tc', 'ts', 'rc', 'rs'];
const rules = [
  {id:'rt_cc', lhs:['rc','tc'], rhs:[[ ['tc','rc'],1 ],[[],new Cut(0,-1)]], source:'H70/H72 high canonical mode'},
  {id:'rt_cs', lhs:['rc','ts'], rhs:[[ ['ts','rc'],1 ]], source:'H70/H72 distinct modes'},
  {id:'rt_sc', lhs:['rs','tc'], rhs:[[ ['tc','rs'],1 ]], source:'H70/H72 distinct modes'},
  {id:'rt_ss', lhs:['rs','ts'], rhs:[[ ['ts','rs'],1 ],[[],new Cut(0,-1)]], source:'H70/H72 high canonical mode'},
  {id:'tt', lhs:['ts','tc'], rhs:[[ ['tc','ts'],1 ]], source:'H70/H72 commuting coordinates'},
  {id:'rr', lhs:['rs','rc'], rhs:[[ ['rc','rs'],1 ]], source:'H70/H72 commuting momenta'}
];
const s = new Presentation({tokens,rules});
const audit = s.audit();
assert.equal(audit.status, 'CONFLUENT_BY_CHECKED_DIAMONDS');
assert(audit.criticalPairs > 0);
for (const pair of audit.resolutions) {
  assert(s.replay(pair.left));
  assert(s.replay(pair.right));
}
const values = Object.fromEntries(tokens.map(name => [name,s.word([name])]));
assert.equal(daggerGate(s,values).status, 'DAGGER_DESCENDS');

const tc=values.tc, ts=values.ts, rc=values.rc, rs=values.rs;
const ln = tc.scale(new Cut('1/4')).minus(rs);
const lm = ts.scale(new Cut('1/4')).plus(rc);
const proof = proveEquality(bracket(ln,lm), s.one().scale(new Cut(0,'1/2')));
assert.equal(proof.status, 'EQUAL_IN_DECLARED_QUOTIENT');
assert(s.replay(proof.certificate));

// Attempting to delete even one high canonical coordinate makes 0 = i*1.
const erased = new Presentation({tokens,rules:rules.concat([
  {id:'erase_tc',lhs:['tc'],rhs:[],source:'deliberately invalid Fourier erasure control'}
])});
assert.equal(erased.audit().status, 'OPEN_CRITICAL_PAIRS');
assert.equal(erased.complete({maxNewRules:10}).status, 'LOCAL_UNIT_COLLAPSE');

// H70's nonconstant-V witness needs both u/P and t/R returns in the 3k mode.
// Unnormalized cosine: [u3,p3]=2i, [t3,r3]=i at hbar=1.
const mixedTokens = ['u3','t3','p3','r3'];
const mixedRules = [
  {id:'pu',lhs:['p3','u3'],rhs:[[ ['u3','p3'],1 ],[[],new Cut(0,-2)]],source:'H70/H72 unnormalized u/P mode'},
  {id:'pt',lhs:['p3','t3'],rhs:[[ ['t3','p3'],1 ]],source:'H70/H72 cross pair'},
  {id:'ru',lhs:['r3','u3'],rhs:[[ ['u3','r3'],1 ]],source:'H70/H72 cross pair'},
  {id:'rt',lhs:['r3','t3'],rhs:[[ ['t3','r3'],1 ],[[],new Cut(0,-1)]],source:'H70/H72 unnormalized t/R mode'},
  {id:'tu',lhs:['t3','u3'],rhs:[[ ['u3','t3'],1 ]],source:'H70/H72 coordinate order'},
  {id:'rp',lhs:['r3','p3'],rhs:[[ ['p3','r3'],1 ]],source:'H70/H72 momentum order'}
];
const mixed = new Presentation({tokens:mixedTokens,rules:mixedRules});
assert.equal(mixed.audit().status,'CONFLUENT_BY_CHECKED_DIAMONDS');
const [u3,t3,p3,r3]=mixedTokens.map(name=>mixed.word([name]));
const highN=u3.scale(new Cut('-1/4')).plus(t3.scale(new Cut('-3/8')));
const highM=p3.scale(new Cut('1/2')).minus(r3);
const mixedProof=proveEquality(bracket(highN,highM),mixed.one().scale(new Cut(0,'1/8')));
assert.equal(mixedProof.status,'EQUAL_IN_DECLARED_QUOTIENT');
assert(mixed.replay(mixedProof.certificate));

// A finite matrix is not an exact CCR carrier: tr([T,R])=0 != i*dim.
console.log(JSON.stringify({
  status:'PASS_EXACT_CCR_RETURN',
  pinned_engine:sourcePin,
  critical_pairs:audit.criticalPairs,
  dagger:'DAGGER_DESCENDS',
  bracket:'[L_N,L_M]=i/2 at hbar=kappa=ell^2=1',
  mixed_bracket:'[L_N^(3),L_M^(3)]=i/8 at hbar=kappa=k^2=a=p=1',
  erasure:'LOCAL_UNIT_COLLAPSE'
}));
