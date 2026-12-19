// Renders story.html to frames and pipes them into ffmpeg.
// usage: node render.js out.mp4 [fps] [stillsDir]
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path'),fs=require('fs');
(async()=>{
  const out=process.argv[2]||'video.mp4',fps=+(process.argv[3]||30),stills=process.argv[4];
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:1280}});
  const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto('file://'+path.join(__dirname,'story.html'));await p.waitForFunction('window.READY');
  if(errs.length)throw new Error(errs.join('\n'));
  const dur=await p.evaluate('DURATION'),scenes=await p.evaluate('SCENES');
  if(stills){fs.mkdirSync(stills,{recursive:true});
    for(const [i,s] of scenes.entries()){const u=await p.evaluate(t=>{frame(t);return document.getElementById('c').toDataURL('image/jpeg',.85)},s.t0+s.d*.62);
      fs.writeFileSync(`${stills}/s${String(i).padStart(2,'0')}.jpg`,Buffer.from(u.split(',')[1],'base64'))}
    await b.close();console.log('stills',scenes.length,'dur',dur);return}
  const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r',String(fps),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','medium',out],{stdio:['pipe','inherit','inherit']});
  const n=Math.round(dur*fps);
  for(let i=0;i<n;i++){const u=await p.evaluate(t=>{frame(t);return document.getElementById('c').toDataURL('image/jpeg',.93)},i/fps);
    if(!ff.stdin.write(Buffer.from(u.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();
  if(errs.length)console.log('page errors',errs);console.log('frames',n,'dur',dur);
})();
