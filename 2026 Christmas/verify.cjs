const fs=require('fs'),vm=require('vm'),assert=require('assert')
const page=fs.readFileSync('Alpine-I.html','utf8').split('<script>')[1].split('</script>')[0]
const moves=[]
const uniforms={}
const gl=new Proxy({uniform2fv(k,v){uniforms[k]=v},getUniformLocation(_,k){return k},uniform3fv(k,v){uniforms[k]=v;if(k==='move'||k==='cord')moves.push([k,...v])},getShaderParameter(){return true}},{get:(o,k)=>o[k]||(()=>{})})
const tags={}
const env={atob,console,assert,ResizeObserver:class{observe(){}},devicePixelRatio:1,document:{getElementById(id){return tags[id]??=( {classList:{toggle(){}},setAttribute(){},children:[],clientWidth:1400,clientHeight:760,style:{},getContext(){return gl}} )}}}
Object.assign(env,{uniforms,performance:{now:()=>0},requestAnimationFrame:cb=>{env.next=cb;return 1},cancelAnimationFrame:()=>{env.next=null}})
env.moves=moves;vm.runInNewContext(page+`
assert(items.length===28);assert(travel===-17)
for(let pos of [-140,0,140]){
 travel=pos;moves.length=0;draw()
 const pack=moves.filter(q=>q[0]==='move'),cords=moves.filter(q=>q[0]==='cord')
 for(let [i,item] of items.entries()){
 const g=item.group;let dir=['rear','second'].includes(g)?-1:1
 if(['chair','second'].includes(g))assert(pack[i][1]===dir*(pos+75)&&pack[i][3]===parkedDrop-sag+rise(pos))
 if(['front','rear'].includes(g))assert(cords[i][1]===dir*(pos+75)&&cords[i][2]===parkedDrop-sag+rise(pos))
 }}
assert($('scale').innerHTML.includes('46 cm'));view(2);assert($('scale').innerHTML.includes('21.7 cm'));$('dims').onclick();assert(!$('scale').innerHTML);$('dims').onclick();for(let i=0;i<6;i++){select(i);for(let j=0;j<6;j++)view(j)}
for (let x=-140;x<=140;x++){let h=50-rise(x);assert(Math.abs(Math.hypot(220+x,h)+Math.hypot(220-x,h)-2*Math.hypot(220,50))<.0001)}
assert(rise(0)===0);assert(rise(-140)===rise(140));select(0);travel=140;draw()
select(4);assert(split===1);$('play').onclick();assert(split===0);$('play').onclick();assert(split===1)
$('slider').oninput({target:{value:42}});assert(split===.42);select(0);assert(travel===140)
select(2);assert(split===0);$('play').onclick();assert(split===1);select(0);select(5);assert(split===1);$('play').onclick();assert(split===0);$('icing').onclick();assert(!stripes)
select(0)
for(let f=50;f<=130;f+=5){
 $('sag').oninput({target:{value:f}})
 for(let x=-140;x<=140;x++){
  let h=f-rise(x)
  assert(Math.abs(Math.hypot(220+x,h)+Math.hypot(220-x,h)-2*Math.hypot(220,f))<1e-6)
  assert(160.74-h>30)
 }
 assert((momentRatio()>1)===(f<103.17))
}
function checkJoint(percent){
 moves.length=0;draw()
 const parts=moves.filter(q=>q[0]==='move')
 assert(parts.length===3)
 assert(parts[0][3]===0&&parts[1][3]===0&&Math.abs(parts[2][3]-3.4*percent)<.001)
 const U=uniforms
 for(const [i,p] of items.filter(p=>p.name.startsWith('L ')&&['firA','firB','base'].includes(p.group)).entries()){
  const bb=objects.find(o=>o[0]===p.name)[2]
  for(let bit=0;bit<8;bit++){
   let pt=[0,1,2].map(j=>bb[j+(((bit>>j)&1)*3)]+parts[i][j+1]-U.center[j])
   for(let j=0;j<2;j++){
    let normal=j===0?U.rt:U.up
    let ndc=pt.reduce((v,c,k)=>v+normal[k]*c,0)*U.s[j]+U.pan[j]
    assert(Math.abs(ndc)<1,'Clipped tree '+p.name+' at '+percent+' percent')
   }
  }
 }
}
for(let [w,h] of [[1400,760],[390,480],[720,310]]){
 c.clientWidth=w;c.clientHeight=h;select(1)
 assert(split===0&&!$('slider').disabled&&!$('play').disabled&&$('dist').textContent==='Seated')
 $('play').onclick();next(525);checkJoint(50);next(1050);checkJoint(100)
 assert($('play').textContent==='Assemble')
 $('play').onclick();next(1050);checkJoint(0)
 for(let j=0;j<4;j++){
  view(j)
  for(let i=0;i<=100;i+=5){$('slider').oninput({target:{value:i}});checkJoint(i)}
 }
 $('play').onclick();select(0);assert(next===null&&jointFrame===0)
}
console.log('Joint transforms, full extraction, animation, reassembly and clipping checks passed in four views and three viewport sizes.')
console.log('Viewer JS travel, sag, clearance and torque ratio OK')
`,env)
