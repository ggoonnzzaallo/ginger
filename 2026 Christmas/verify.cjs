const fs=require('fs'),vm=require('vm'),assert=require('assert')
const page=fs.readFileSync('Alpine-G.html','utf8').split('<script>')[1].split('</script>')[0]
const moves=[]
const gl=new Proxy({getUniformLocation(_,k){return k},uniform3fv(k,v){if(k==='move'||k==='cord')moves.push([k,...v])},getShaderParameter(){return true}},{get:(o,k)=>o[k]||(()=>{})})
const tags={}
const env={atob,console,assert,ResizeObserver:class{observe(){}},devicePixelRatio:1,document:{getElementById(id){return tags[id]??=( {classList:{toggle(){}},setAttribute(){},children:[],clientWidth:1400,clientHeight:760,getContext(){return gl}} )}}}
env.moves=moves;vm.runInNewContext(page+`
assert(items.length===28);assert(travel===-75)
for(let pos of [-140,0,140]){
 travel=pos;moves.length=0;draw()
 const pack=moves.filter(q=>q[0]==='move'),cords=moves.filter(q=>q[0]==='cord')
 for(let [i,item] of items.entries()){
 const g=item.group;let dir=['rear','second'].includes(g)?-1:1
 if(['chair','second'].includes(g))assert(pack[i][1]===dir*(pos+75)&&pack[i][3]===rise(pos)-rise(-75))
 if(['front','rear'].includes(g))assert(cords[i][1]===dir*(pos+75)&&cords[i][2]===rise(pos)-rise(-75))
 }}
assert($('scale').innerHTML.includes('46 cm'));view(2);assert($('scale').innerHTML.includes('22.4 cm'));$('dims').onclick();assert(!$('scale').innerHTML);$('dims').onclick();for(let i=0;i<6;i++){select(i);for(let j=0;j<6;j++)view(j)}
for (let x=-140;x<=140;x++){let h=50-rise(x);assert(Math.abs(Math.hypot(220+x,h)+Math.hypot(220-x,h)-2*Math.hypot(220,50))<.0001)}
assert(rise(0)===0);assert(rise(-140)===rise(140));select(0);travel=140;draw()
select(4);assert(split===1);$('play').onclick();assert(split===0);$('play').onclick();assert(split===1)
$('slider').oninput({target:{value:42}});assert(split===.42);select(0);assert(travel===140)
select(2);assert(split===0);$('play').onclick();assert(split===1);select(0);select(5);assert(split===1);$('play').onclick();assert(split===0);$('icing').onclick();assert(!stripes)
console.log('Viewer JS geometry and travel OK')
`,env)
