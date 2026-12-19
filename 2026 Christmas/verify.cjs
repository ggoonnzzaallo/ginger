const fs=require('fs'),vm=require('vm'),assert=require('assert')
const page=fs.readFileSync('Alpine-E.html','utf8').split('<script>')[1].split('</script>')[0]
const gl=new Proxy({getShaderParameter(){return true}},{get:(o,k)=>o[k]||(()=>{})})
const tags={}
const env={atob,console,assert,ResizeObserver:class{observe(){}},devicePixelRatio:1,document:{getElementById(id){return tags[id]??=( {classList:{toggle(){}},setAttribute(){},children:[],clientWidth:1200,clientHeight:760,getContext(){return gl}} )}}}
vm.runInNewContext(page+`
assert(items.length===21);for(let i=0;i<6;i++){select(i);for(let j=0;j<6;j++)view(j)}
for (let x=-120;x<=120;x++){let h=43-rise(x);assert(Math.abs(Math.hypot(190+x,h)+Math.hypot(190-x,h)-2*Math.hypot(190,43))<.0001)}
assert(rise(0)===0);assert(rise(-120)===rise(120));select(0);travel=120;draw()
select(4);assert(split===1);$('play').onclick();assert(split===0);$('play').onclick();assert(split===1)
$('slider').oninput({target:{value:42}});assert(split===.42);select(0);assert(travel===120)
select(2);assert(split===0);$('play').onclick();assert(split===1);select(0);select(5);assert(split===1);$('play').onclick();assert(split===0);$('icing').onclick();assert(!stripes)
console.log('Viewer JS geometry and travel OK')
`,env)
