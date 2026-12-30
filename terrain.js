// Each surface sample has a corresponding point on the original circular TR mark.
const canvas = document.querySelector('.intro canvas');
const ctx = canvas.getContext('2d');
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const shape = document.querySelector('#shape');
const interval = 5000;
const cols = 49, rows = 25;
const pointer = {x: -200, y: -200};
let logo = true, blend = 1, visible = false, deadline = 0;
let frame, previous = 0, time = 0;

function mark(i) {
  const t = (i * 577 % (rows * cols)) / (rows * cols);
  if (t < .51) {
    const angle = t * 2 * Math.PI / .51;
    return [320 + 153*Math.cos(angle), 207 + 153*Math.sin(angle)];
  }
  const strokes = [[224,136,411,136], [264,136,264,290],
                   [306,136,306,290], [411,136,306,210], [306,210,411,290]];
  const k = (t-.51)*5/.49;
  const [x,y,u,v] = strokes[Math.floor(k)];
  return [x+(u-x)*(k%1),y+(v-y)*(k%1)];
}
const dots = Array.from({length: rows*cols}, (_,i) => ({
  target: mark(i), phase: i*23.67, x:0, y:0
}));

function draw() {
  const scale = canvas.width/640;
  ctx.setTransform(scale,0,0,scale,0,0);
  ctx.clearRect(0,0,640,430);
  ctx.strokeStyle = '#ff9b6a';
  ctx.lineWidth = .85;
  for (let i=0; i<dots.length; i++) {
    const d = dots[i], u = i%cols/48, v = Math.floor(i/cols)/24;
    const edge = Math.pow(Math.abs(2*u-1),5);
    const height = 62*Math.sin(6.6*u+3*v+time) + 28*Math.cos(10*u-4*v-time*.7);
    const x = 33+525*u+56*v + edge*34*Math.sin(d.phase+time);
    const y = 107+187*v+height + edge*64*Math.cos(d.phase-time);
    const drift = i%9===0 ? 1 : 0;
    d.x = x + blend*(d.target[0]-x + drift*90*Math.sin(d.phase+time));
    d.y = y + blend*(d.target[1]-y + drift*68*Math.cos(d.phase-time));
    const dx=d.x-pointer.x, dy=d.y-pointer.y;
    const force=Math.max(0,1-Math.hypot(dx,dy)/106);
    d.x += dx*force*.68;
    d.y += dy*force*.68;
    d.light = .35 + .48*v + force;
    d.radius = .7 + .85*v + (i%31===0?1.5:0) + force*1.5;
  }
  function connect(a,b) {
    const length = Math.hypot(a.x-b.x,a.y-b.y);
    if(length>52) return;
    ctx.globalAlpha = (1-length/52)*.52*(1-blend);
    ctx.beginPath();
    ctx.moveTo(a.x,a.y);
    ctx.lineTo(b.x,b.y);
    ctx.stroke();
  }
  if(blend<1) dots.forEach((d,i)=>{
    if(i%cols) connect(d,dots[i-1]);
    if(i>=cols) connect(d,dots[i-cols]);
  });
  dots.forEach((d,i)=>{
    ctx.globalAlpha = Math.min(1,d.light);
    ctx.fillStyle = i%31===0 ? '#ffe0bf' : '#ff914f';
    ctx.beginPath();
    ctx.arc(d.x,d.y,d.radius,0,Math.PI*2);
    ctx.fill();
  });
}

function animate(now) {
  if (now >= deadline) {
    logo = !logo;
    deadline = now + interval;
  }
  if (now - previous >= 32) {
    const dt = Math.min(now-previous,60)/1000;
    time += dt*.52;
    blend = Math.max(0, Math.min(1, blend + (logo?1:-1)*dt*1.35));
    draw();
    previous = now;
  }
  frame = requestAnimationFrame(animate);
}

function refresh() {
  cancelAnimationFrame(frame);
  previous = performance.now();
  deadline = previous + interval;
  if (reduced.matches) blend = Number(logo);
  shape.setAttribute('aria-label', reduced.matches && !logo ? 'Show TR monogram' : 'Show particle wave');
  draw();
  if (visible && !document.hidden && !reduced.matches) frame = requestAnimationFrame(animate);
}

// Activating the illustration always gives the wave a fresh five seconds.
// With reduced motion, each activation changes the still image manually.
shape.onclick = () => {
  logo = reduced.matches ? !logo : false;
  refresh();
};
document.addEventListener('visibilitychange', refresh);
canvas.onpointermove = event => {
  if (reduced.matches || event.pointerType === 'touch') return;
  const rect=canvas.getBoundingClientRect();
  pointer.x=(event.clientX-rect.left)*640/rect.width;
  pointer.y=(event.clientY-rect.top)*430/rect.height;
};
canvas.onpointerleave = () => {pointer.x = pointer.y = -200;};
reduced.addEventListener('change',refresh);
// Keep the original aspect ratio and avoid allocating desktop-sized buffers on phones.
new ResizeObserver(([entry]) => {
  const width = entry.contentRect.width;
  if (!width) return;
  const units = Math.min(20, Math.max(1, Math.ceil(width * devicePixelRatio / 64)));
  if (canvas.width !== units * 64) {
    canvas.width = units * 64;
    canvas.height = units * 43;
    draw();
  }
}).observe(canvas);
new IntersectionObserver(([entry]) => {
  visible = entry.isIntersecting;
  refresh();
}).observe(canvas);
refresh();
