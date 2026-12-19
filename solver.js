'use strict';
const ALL=[];
for(let a=0;a<10;a++)for(let b=0;b<10;b++)for(let c=0;c<10;c++)for(let d=0;d<10;d++)if(new Set([a,b,c,d]).size===4)ALL.push({s:`${a}${b}${c}${d}`,m:(1<<a)|(1<<b)|(1<<c)|(1<<d)});
const pc=new Uint8Array(1024);for(let i=1;i<1024;i++)pc[i]=pc[i>>1]+(i&1);
function score(g,a){let h=0;for(let i=0;i<4;i++)h+=g.s[i]===a.s[i];return h*5+pc[g.m&a.m]-h;}
function suggest(candidates){if(candidates.length===5040)return ALL.find(x=>x.s==='1234');if(candidates.length===1)return candidates[0];const set=new Set(candidates.map(x=>x.s));let best=null,w=Infinity,e=Infinity,p=Infinity;for(const g of ALL){const bins=new Uint16Array(25);let worst=0;for(const a of candidates){worst=Math.max(worst,++bins[score(g,a)]);if(worst>w)break;}if(worst>w)continue;let sum=0;for(const n of bins)sum+=n*n;const pen=set.has(g.s)?0:1;if(worst<w||(worst===w&&(sum<e||(sum===e&&pen<p)))){best=g;w=worst;e=sum;p=pen;}}return best;}
