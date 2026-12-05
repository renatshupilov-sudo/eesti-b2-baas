"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const { observed, stateAt, onsetObs, endObs, obsIndex } = require("./monitor-stats.js");
const a=1800000000;
const row=(m,s,extras={})=>({id:"fi:100971",at:a+m*60,s,by:"wx",...extras});
test("continuous dry observations establish dry forecast window",()=>{
  assert.equal(observed(Array.from({length:7},(_,i)=>row(i*10,"no")),a,true),"n");
});
test("sparse dry observations do not establish dryness",()=>{
  assert.equal(observed([row(0,"no"),row(60,"no")],a,true),null);
});
test("zero hourly totals cover their own window",()=>{
  assert.equal(observed([row(60,"unknown",{pr1h:0,prAt:a+3600})],a,true),"n");
});
test("positive totals outside window do not prove rain inside",()=>{
  assert.equal(observed([row(30,"unknown",{pr1h:1,prAt:a+1800})],a,true),null);
});
test("point observation after horizon does not establish rain",()=>{
  assert.equal(observed([row(65,"yes")],a,true),null);
});
test("initial state never looks forward",()=>{
  assert.equal(stateAt([row(5,"no")],a),null);
  assert.equal(stateAt([row(-5,"yes"),row(5,"no")],a).s,"yes");
});
test("onset and end use observation brackets",()=>{
  assert.deepEqual(onsetObs([row(-5,"no"),row(5,"no"),row(15,"yes")],a),{lo:a+300,hi:a+900});
  assert.deepEqual(endObs([row(-5,"yes"),row(5,"yes"),row(15,"no")],a),{lo:a+300,hi:a+900});
});
test("large observation gap does not establish transition",()=>{
  assert.equal(onsetObs([row(-5,"no"),row(60,"yes")],a),null);
});
test("historical samples are indexed alongside current observation",()=>{
 const r={c:{helsinki:{obs:{p:row(10,"no"),history:[{id:"fi:100971",at:a,p:row(0,"no"),t:2}]}}}};
 const idx=obsIndex([r],"helsinki");
 assert.equal(idx.P.get("fi:100971").length,2);
 assert.equal(idx.T.get("fi:100971").get(a),2);
});
