// Run: node verify_classical.cjs w_06245_nl_certificate.txt
function verify(raw){
 const ok=(x,m)=>{if(!x)throw Error(m)},P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],G=[];
 for(const p of P)for(const a of P)for(const b of P)for(const c of P){const s=[a,b,c];G.push(Array.from({length:27},(_,j)=>{const i=j/9|0,u=(i+1)%3,v=(i+2)%3,z=[],n=p[i];z[p[u]]=s[u][j%9/3|0];z[p[v]]=s[v][j%3];return 9*n+3*z[(n+1)%3]+z[(n+2)%3]}))}
 ok(new Set(G.map(g=>g.join())).size===1296,"group");
 let burn=0;for(const g of G){const seen=new Set;let c=0;for(let i=0;i<27;i++)if(!seen.has(i)){c++;for(let j=i;!seen.has(j);j=g[j])seen.add(j)}burn+=2**c}
 const lines=raw.trim().split(/\r?\n/),starts=lines.map((s,i)=>i>9&&s.startsWith("q(")?i:-1).filter(i=>i>=0);
 ok(starts.length===4,"blocks");
 const name=s=>9*"ABC".indexOf(s[0])+3*Number(s[1])+Number(s[2]),key=a=>a.slice().sort((x,y)=>x-y).join(),hex=s=>(s[0]==="-"?-1n:1n)*BigInt("0x"+s.replace(/^[+-]/,"")),B=2n**24n,blocks=[];
 function sources(nodes){const out=new Set;for(const j of nodes){const p=j/9|0;out.add(3*((p+1)%3)+(j%9/3|0));out.add(3*((p+2)%3)+j%3)}return out}
 for(let i=0;i<4;i++){
  const st=starts[i],[K,R]=lines[st].match(/^q\((.*?) , (.*?)\) =/).slice(1).map(s=>s.split(",").map(name)),L=K.concat(R),n=L.length,k=K.length,r=R.length,N=Number(hex(lines[st+1])),coef=lines.slice(st+2,st+2+N).map(hex);
  ok(N===[996,3794,3794,3794][i]&&st+2+N===(starts[i+1]??lines.length),"coefficient count");
  const C=new Map,H=[];for(const g of G){const A=K.map(j=>g[j]),B=R.map(j=>g[j]),a=sources(A),b=sources(B);ok([...a].every(x=>!b.has(x)),"source overlap");const h=key(A)+"|"+key(B);if(!C.has(h))C.set(h,L.map(j=>g[j]));if(h===key(K)+"|"+key(R))H.push(L.map(j=>L.indexOf(g[j])))}
  ok(H.length===48&&C.size===27,"stabilizer/cosets");
  const f=new Array(1<<n);let ix=0;for(let e=0;e<f.length;e++)if(f[e]===undefined){const v=coef[ix++];ok(typeof v==="bigint","orbit index");for(const h of H){let y=0;for(let j=0;j<n;j++)if((e>>(n-1-j))&1)y|=1<<(n-1-h[j]);ok(f[y]===undefined||f[y]===v,"overlap");f[y]=v}}
  ok(ix===N&&f.every(x=>typeof x==="bigint"),"orbit coefficients");
  const wt=j=>k===1?(j===0?28996n:19004n):((j&1)+((j>>1)&1)+((j>>2)&1)===1?12245n:2253n);
  ok(Array.from({length:1<<k},(_,j)=>wt(j)).reduce((a,b)=>a+b,0n)===48000n,"normalize");
  const hi=new Int32Array(f.length),lo=new Uint32Array(f.length);
  for(let y=0;y<(1<<r);y++){let avg=0n;for(let j=0;j<(1<<k);j++)avg+=wt(j)*f[(j<<r)|y];for(let j=0;j<(1<<k);j++){const e=(j<<r)|y,T=48000n*f[e]-avg,l=(T%B+B)%B,h=(T-l)/B;ok(h>=-2147483648n&&h<=2147483647n,"limb");hi[e]=Number(h);lo[e]=Number(l)}}
  let max=0n;
  for(let ix=0;ix<hi.length;ix++) {
   const T=BigInt(hi[ix])*B+BigInt(lo[ix]);
   if(T>max)max=T;if(-T>max)max=-T;
  }
  ok(max===[5651238847031228n,1155161785128032n,1155161785128032n,1155161785128032n][i],"maxima");
  console.log("Block",i,"exact max |T|",String(max));
  const maps=[];for(const nodes of C.values()){const t=new Uint32Array(1536);for(let p=0;p<3;p++)for(let m=0;m<512;m++)for(let j=0;j<n;j++){const q=nodes[j];if((q/9|0)===p&&(m>>(q%9)&1))t[p*512+m]|=1<<(n-1-j)}t.yMask=(1<<r)-1;
 t.pat=Array.from({length:8},(_,x)=>K.reduce((a,_,i)=>2*a+((x>>(2-(nodes[i]/9|0)))&1),0)<<r);
 maps.push(t)}
  blocks.push({K,R,k,r,n,f,wt,hi,lo,maps,C,max});
 }
 const tab=new Uint32Array(1296*1536);for(let i=0;i<1296;i++)for(let p=0;p<3;p++)for(let m=0;m<512;m++)for(let j=0;j<9;j++)if(m>>j&1)tab[1536*i+512*p+m]|=1<<G[i][9*p+j];
 for(const z of blocks){z.ff=Float64Array.from(z.f,x=>{ok(x<2n**44n&&x>-(2n**44n),"f precision");return Number(x)})}
 const grad=new Float64Array(8);let bestD=1n,bestM=1n,mask=-1,pair=[],maxD=0n;
 const seen=new Uint8Array(1<<24),base=Number(B);let count=0,covered=0,mh=Infinity,ml=0,arg=-1;
 // At most 108 Int32 high limbs and 108 unsigned 24-bit low limbs:
 // every integer Number sum and carry is below 2^53, hence exact.
 for(let e=0;e<(1<<27);e++){if(seen[e>>3]&(1<<(e&7)))continue;const a=e&511,b=e>>9&511,c=e>>18;let h=0,l=0;grad.fill(0);
  for(const z of blocks)for(const t of z.maps){const j=t[a]|t[512+b]|t[1024+c];h+=z.hi[j];l+=z.lo[j]; const y=j&t.yMask;
  for(let i=0;i<8;i++)grad[i]+=z.ff[t.pat[i]+y]}h+=Math.floor(l/base);l%=base;if(h<mh||h===mh&&l<ml){mh=h;ml=l;arg=e}count++;
  const m=BigInt(h)*B+BigInt(l),hi=Math.max(...grad),lo=Math.min(...grad),d=48000n*BigInt(hi-lo);
  if(d>maxD)maxD=d;
  if(m*bestD<bestM*d){bestM=m;bestD=d;mask=e;pair=[grad.indexOf(hi),grad.indexOf(lo)]}
  for(let i=0;i<1296;i++){const o=i*1536,y=tab[o+a]|tab[o+512+b]|tab[o+1024+c],j=y>>3,m=1<<(y&7);if(!(seen[j]&m)){seen[j]|=m;covered++}}
 }
 ok(covered===2**27&&seen.every(x=>x===255)&&count===burn/1296,"coverage/Burnside");
 const margin=BigInt(mh)*B+BigInt(ml);let direct=0n;
 for(const z of blocks)for(const g of G){let e=0;for(const j of z.K.concat(z.R))e=2*e+(arg>>g[j]&1);const y=e&((1<<z.r)-1);let avg=0n;for(let j=0;j<(1<<z.k);j++)avg+=z.wt(j)*z.f[(j<<z.r)|y];direct+=48000n*z.f[e]-avg}
 ok(margin>0n&&direct===48n*margin,"separation/full group");
 const b=27n*blocks.reduce((s,z)=>s+z.max,0n);
 ok(margin*1000000n>b,"TV=1/2000000");
 ok(bestM===257871722541n && bestD===32807738426832000n && mask===898687,"radius witness");
 ok(bestM*1000000n>4n*bestD,"claimed ball");
 const independent=Array(8).fill(0n);
 for(const z of blocks)for(const g of G){
  let y=0; for(const j of z.R)y=2*y+((mask>>g[j])&1);
  for(let x=0;x<8;x++){let r=0;for(const j of z.K)r=2*r+((x>>(2-Math.floor(g[j]/9)))&1);
   independent[x]+=48000n*z.f[(r<<z.r)+y]}}
 const range=independent.reduce((a,b)=>a>b?a:b)-independent.reduce((a,b)=>a<b?a:b);
 ok(range===48n*bestD,"full-group slope");
 console.log("B",String(b));console.log({bestM,bestD,mask,pair,maxD,radius:Number(bestM)/Number(bestD)});
 return {orbits:count,burnside:burn/1296,covered,margin:String(margin),arg,fullGroup:String(direct)};
}
const raw=require("node:fs").readFileSync(process.argv[2]);
const sha=require("node:crypto").createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
if(sha!=="07396325b624eb602da36279747e8f62cef7909e")throw Error("wrong source blob");
console.log(JSON.stringify(verify(raw.toString("utf8")),null,2));
