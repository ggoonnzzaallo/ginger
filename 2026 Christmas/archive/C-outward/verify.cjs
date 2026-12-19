const fs=require('fs'),vm=require('vm'),assert=require('assert')
const page=fs.readFileSync('Alpine-C.html','utf8').split('<script>')[1].split('</script>')[0]
const gl=new Proxy({getShaderParameter(){return true}},{get:(o,k)=>o[k]||(()=>{})})
const tags={}
const env={atob,console,assert,ResizeObserver:class{observe(){}},devicePixelRatio:1,document:{getElementById(id){return tags[id]??=( {children:[],clientWidth:1200,clientHeight:760,getContext(){return gl}} )}}}
vm.runInNewContext(page+`
assert(items.length===19);for(let i=0;i<4;i++){select(i);for(let j=0;j<6;j++)view(j)}
for (let x=-110;x<=110;x++){let h=36-rise(x);assert(Math.abs(Math.hypot(160+x,h)+Math.hypot(160-x,h)-328)<.0001)}
assert(rise(0)===0);assert(rise(-110)===rise(110));select(0);travel=110;draw()
console.log('Viewer JS geometry and travel OK')
`,env)
