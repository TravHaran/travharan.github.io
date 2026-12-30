// A projected height field with an illustrative route over the saddle.
const canvas = document.querySelector('canvas');
const ctx = canvas.getContext('2d');
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
function draw(progress) {
  const scale = canvas.width / 640;
  ctx.setTransform(scale, 0, 0, scale, 0, 0);
  ctx.clearRect(0, 0, 640, 430);
  // A fixed star field keeps the backdrop stable during playback.
  for (let i=1; i<120; i++) {
    ctx.fillStyle = i%4 ? "#facaa744" : "#ffdcb98a";
    ctx.fillRect((i*107.3)%640, (i*i*47.9)%420, i%2+1, i%2+1);
  }
  const peak = (x, y, r) => Math.exp(-(x*x + y*y) / r);
  function project(x,y) {
    const height = 171*peak(x-7,y+9,48) + 97*peak(x+9,y+7,42)
      + 83*peak(x-10,y-9,34) + 54*peak(x+11,y-10,49)
      + (3*Math.sin(x*.8+y*.6)+4*Math.cos(y*.9-x*.2)+3*Math.cos(x*.6-y*.7))
        * peak(x,y,500);
    return [320+10*x-5.3*y, 257+3.05*x+5.7*y-height];
  }
  // Render the far rows first to hide the grid behind each ridge.
  ctx.lineWidth = .8;
  for (let y=-20; y<20; y++) {
    for (let x=-20; x<20; x++) {
      const points = [project(x,y),project(x+1,y),project(x+1,y+1),project(x,y+1)];
      const lift = (257+3.05*x+5.7*y-points[0][1])/170;
      ctx.fillStyle = 'rgb('+(28+69*lift)+','+(26+16*lift)+',27)';
      ctx.strokeStyle = 'rgba(255,153,98,'+(.34+lift*.55)+')';
      ctx.beginPath();
      points.forEach(p=>ctx.lineTo(...p));
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    }
  }
  const route = [[-16,14],[-12,5],[-5,2],[-1,5],[4,3],[9,0],[15,-4],[17,-14]];
  ctx.strokeStyle='#ff874b';
  ctx.fillStyle='#fff4df';
  ctx.lineWidth=3;
  ctx.shadowColor='#ff6222';
  ctx.shadowBlur=10*scale;
  ctx.beginPath();
  for(let i=0;i<=140*progress;i++) {
    const k=Math.min(6,Math.floor(i/20)), f=i/20-k;
    const p=project(...route[k].map((v,j)=>v+(route[k+1][j]-v)*f));
    ctx.lineTo(...p);
  }
  ctx.stroke();
  route.forEach(([x,y],i)=>{
    if(i>7*progress) return;
    const p=project(x,y);
    const end = i===0 || i===7;
    ctx.beginPath();
    ctx.arc(...p,end?6:3,0,Math.PI*2);
    ctx.fill();
    ctx.stroke();
    if(end){
      ctx.beginPath();
      ctx.arc(...p,13,0,Math.PI*2);
      ctx.lineWidth=1.5;
      ctx.stroke();
      ctx.lineWidth=3;
    }
  });
  ctx.shadowBlur=0;
}
let frame;
function replay() {
  cancelAnimationFrame(frame);
  const start=performance.now();
  function step(t) {
    const progress=reduced.matches?1:Math.min(1,Math.max(0,(t-start)/1500));
    draw(progress);
    if(progress<1) frame=requestAnimationFrame(step);
  }
  frame=requestAnimationFrame(step);
}
draw(1);
document.querySelector('#replay').addEventListener('click',replay);
