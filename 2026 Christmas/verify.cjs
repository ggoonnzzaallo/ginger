const fs=require('fs'),vm=require('vm'),assert=require('assert')
const page=fs.readFileSync('Alpine-B.html','utf8').split('<script>')[1].split('</script>')[0]
const gl=new Proxy({getShaderParameter(){return true}},{get:(o,k)=>o[k]||(()=>{})})
const tags={}
const env={atob,console,assert,ResizeObserver:class{observe(){}},devicePixelRatio:1,document:{getElementById(id){return tags[id]??=( {children:[],clientWidth:1200,clientHeight:760,getContext(){return gl}} )}}}
vm.runInNewContext(page+`
assert(items.length===37);for(let i=0;i<4;i++){select(i);for(let j=0;j<6;j++)view(j)}
for (let j=0;j<=100;j++){let [x,y]=track(j*L/100);assert(Math.abs(Math.hypot(Math.max(0,Math.abs(x)-170),y)-91)<1e-5)}
assert(Math.hypot(...track(0).map((e,k)=>track(L)[k]-e))<.0001)
console.log('Viewer JS geometry and travel OK')
`,env)
