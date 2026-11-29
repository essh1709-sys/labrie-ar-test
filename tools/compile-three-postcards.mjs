// Compile two new card fronts and merge with the existing, working original .mind.
// Preserve the old image target at index 0, and append cards at indices 1 and 2.
import fs from 'node:fs/promises';
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import path from 'node:path';

const pkg=path.resolve('.build/package.json');
const require=createRequire(pkg);
const {loadImage}=require('canvas');
const {decode,encode}=require('@msgpack/msgpack');
const modulePath=pathToFileURL(path.resolve('.build/node_modules/mind-ar/src/image-target/offline-compiler.js')).href;
const {OfflineCompiler}=await import(modulePath);

const original=decode(new Uint8Array(await fs.readFile('targets.mind')));
if(original.v!==2 || !Array.isArray(original.dataList)|| original.dataList.length<1) {
  throw new Error('Unsupported original MindAR file; existing target must not be overwritten.');
}
const src=[
 'assets/labrie-card-holiday-target.jpg',
 'assets/labrie-card-tasting-target.jpg'
];
for(const filename of src) {
 await fs.access(filename);
}
const images=await Promise.all(src.map(p=>loadImage(p)));
console.log('Target sizes',images.map(i=>[i.width,i.height]));
const compiler=new OfflineCompiler();
const dataList=await compiler.compileImageTargets(images,(progress)=>{
 if(Math.round(progress)%10===0)console.log('Features',Math.round(progress),'%');
});
console.log('Compiled',dataList.length,'new targets');
const newData=decode(new Uint8Array(await compiler.exportData()));
if(newData.v!==original.v||newData.dataList.length!==2)throw new Error('Unexpected compiler target format');
for(let i=0;i<2;i++){
 const data=newData.dataList[i];
 const features=data.matchingData?.reduce((n,m)=>n+(m.maximaPoints?.length||0)+(m.minimaPoints?.length||0),0)||0;
 console.log(src[i], 'matching features:',features, 'tracking:',data.trackingData?.length);
 if(features<20)throw new Error('Too few matching features for '+src[i]);
}
const targets=[...original.dataList,...newData.dataList];
const output=Buffer.from(encode({v:original.v,dataList:targets}));
await fs.writeFile('targets-three.mind',output);
console.log('Result:',targets.length,'tracked cards; original kept first; bytes:',output.length);
