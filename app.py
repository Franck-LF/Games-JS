
import streamlit as st

st.set_page_config(
    page_title="Visual Lab",
    page_icon="🔬",
    layout="wide"
)

# CSS général
st.markdown("""
<style>
    .stApp {
        background-color: #0b1020;
        color: white;
    }

    h1, h2, h3 {
        color: #e2e8f0;
    }

    button[data-baseweb="tab"] {
        font-size: 16px;
    }
</style>
""", unsafe_allow_html=True)

st.title("Visual Lab")
st.caption("Laboratoire d'expériences mathématiques et visuelles")

st.divider()

# Création des onglets
tab1, tab2, tab3, tab4 = st.tabs([
    "Particules",
    "Game of Life",
    "Fractales",
    "Univers 3D"
])


# ==================================================
# ONGLET 1 : PARTICULES
# ==================================================

with tab1:

    st.header("Particle Playground")
    st.write("Un système de particules interactives.")

    html = """
    <html>
    <body style="margin:0;background:#080d19;overflow:hidden;">
    <canvas id="c" style="width:100%;height:500px"></canvas>

    <script>
    const canvas=document.getElementById("c");
    const ctx=canvas.getContext("2d");

    function resize(){
        canvas.width=canvas.clientWidth;
        canvas.height=500;
    }
    resize();
    window.addEventListener("resize",resize);

    const mouse={x:-1000,y:-1000};

    canvas.addEventListener("mousemove",e=>{
        const r=canvas.getBoundingClientRect();
        mouse.x=e.clientX-r.left;
        mouse.y=e.clientY-r.top;
    });

    let particles=Array.from({length:500},()=>({
        x:Math.random()*canvas.width,
        y:Math.random()*canvas.height,
        vx:(Math.random()-.5)*1.5,
        vy:(Math.random()-.5)*1.5
    }));

    function animate(){
        ctx.clearRect(0,0,canvas.width,canvas.height);

        particles.forEach(p=>{
            p.x+=p.vx;
            p.y+=p.vy;

            if(p.x<0||p.x>canvas.width)p.vx*=-1;
            if(p.y<0||p.y>canvas.height)p.vy*=-1;

            let dx=p.x-mouse.x;
            let dy=p.y-mouse.y;
            let d=Math.sqrt(dx*dx+dy*dy);

            if(d<120){
                ctx.beginPath();
                ctx.moveTo(p.x,p.y);
                ctx.lineTo(mouse.x,mouse.y);
                ctx.strokeStyle=`rgba(56,189,248,${1-d/120})`;
                ctx.stroke();
            }

            ctx.beginPath();
            ctx.arc(p.x,p.y,2,0,Math.PI*2);
            ctx.fillStyle="#38bdf8";
            ctx.fill();
        });

        requestAnimationFrame(animate);
    }

    animate();
    </script>
    </body>
    </html>
    """

    st.components.v1.html(html, height=510)


# ==================================================
# ONGLET 2 : GAME OF LIFE
# ==================================================

with tab2:

    st.header("Conway's Game of Life")
    st.write("Explore les automates cellulaires.")

    html = """
    <html>
    <body style="background:#101827;color:white;font-family:Arial;text-align:center">

    <button onclick="running=!running">Play / Pause</button>
    <button onclick="step()">Step</button>
    <button onclick="clearGrid()">Clear</button>
    <button onclick="randomize()">Random</button>

    <div style="margin-top:15px">
    <canvas id="c" style="max-width:100%;cursor:pointer"></canvas>
    </div>

    <script>
    const canvas=document.getElementById("c");
    const ctx=canvas.getContext("2d");

    const cols=60,rows=35,cell=12;
    canvas.width=cols*cell;
    canvas.height=rows*cell;

    let grid=Array.from({length:rows},()=>Array(cols).fill(0));
    let running=false;

    function draw(){
        ctx.fillStyle="#101827";
        ctx.fillRect(0,0,canvas.width,canvas.height);

        for(let y=0;y<rows;y++){
            for(let x=0;x<cols;x++){
                if(grid[y][x]){
                    ctx.fillStyle="#38bdf8";
                    ctx.fillRect(x*cell,y*cell,cell-1,cell-1);
                }
            }
        }
    }

    canvas.onclick=e=>{
        const r=canvas.getBoundingClientRect();
        const x=Math.floor((e.clientX-r.left)*cols/r.width);
        const y=Math.floor((e.clientY-r.top)*rows/r.height);

        if(x>=0&&x<cols&&y>=0&&y<rows){
            grid[y][x]=1-grid[y][x];
            draw();
        }
    };

    function step(){
        let next=grid.map(row=>row.slice());

        for(let y=0;y<rows;y++){
            for(let x=0;x<cols;x++){
                let n=0;

                for(let dy=-1;dy<=1;dy++){
                    for(let dx=-1;dx<=1;dx++){
                        if(dx===0&&dy===0)continue;
                        n+=grid[(y+dy+rows)%rows][(x+dx+cols)%cols];
                    }
                }

                next[y][x]=grid[y][x]
                    ?(n===2||n===3?1:0)
                    :(n===3?1:0);
            }
        }

        grid=next;
        draw();
    }

    function clearGrid(){
        grid=grid.map(row=>row.map(()=>0));
        draw();
    }

    function randomize(){
        grid=grid.map(row=>row.map(()=>Math.random()<0.3?1:0));
        draw();
    }

    setInterval(()=>{if(running)step()},100);
    draw();
    </script>
    </body>
    </html>
    """

    st.components.v1.html(html, height=490)


# ==================================================
# ONGLET 3 : FRACTALES
# ==================================================

with tab3:

    st.header("Fractal Playground")
    st.write("Une animation de fractale colorée.")

    html = """
    <html>
    <body style="margin:0;background:#080d19">
    <canvas id="c" style="width:100%;height:500px"></canvas>

    <script>
    const canvas=document.getElementById("c");
    const ctx=canvas.getContext("2d");

    canvas.width=800;
    canvas.height=500;

    let t=0;

    function draw(){
        const w=canvas.width;
        const h=canvas.height;

        const img=ctx.createImageData(w,h);

        for(let y=0;y<h;y++){
            for(let x=0;x<w;x++){
                const zx=(x-w/2)/180;
                const zy=(y-h/2)/180;

                let a=zx,b=zy,n=0;
                const ca=-0.7+Math.sin(t)*0.2;
                const cb=0.27+Math.cos(t)*0.1;

                while(a*a+b*b<4 && n<60){
                    const aa=a*a-b*b+ca;
                    b=2*a*b+cb;
                    a=aa;
                    n++;
                }

                const i=(y*w+x)*4;
                const v=n*4;

                img.data[i]=v;
                img.data[i+1]=80+v*2;
                img.data[i+2]=180+v;
                img.data[i+3]=255;
            }
        }

        ctx.putImageData(img,0,0);
        t+=0.015;
        requestAnimationFrame(draw);
    }

    draw();
    </script>
    </body>
    </html>
    """

    st.components.v1.html(html, height=510)


# ==================================================
# ONGLET 4 : UNIVERS 3D
# ==================================================

with tab4:

    st.header("Universe Playground")
    st.write("Un système de planètes en mouvement.")

    html = """
    <html>
    <body style="margin:0;background:#050816">
    <canvas id="c" style="width:100%;height:500px"></canvas>

    <script>
    const canvas=document.getElementById("c");
    const ctx=canvas.getContext("2d");

    function resize(){
        canvas.width=canvas.clientWidth;
        canvas.height=500;
    }
    resize();
    window.addEventListener("resize",resize);

    let angle=0;

    function draw(){
        ctx.clearRect(0,0,canvas.width,canvas.height);

        const cx=canvas.width/2;
        const cy=canvas.height/2;

        ctx.fillStyle="#facc15";
        ctx.beginPath();
        ctx.arc(cx,cy,22,0,Math.PI*2);
        ctx.fill();

        const planets=[
            {r:65,size:6,speed:1,color:"#38bdf8"},
            {r:110,size:10,speed:.6,color:"#f97316"},
            {r:170,size:14,speed:.35,color:"#a78bfa"}
        ];

        planets.forEach(p=>{
            const a=angle*p.speed;
            const x=cx+Math.cos(a)*p.r;
            const y=cy+Math.sin(a)*p.r;

            ctx.strokeStyle="#334155";
            ctx.beginPath();
            ctx.arc(cx,cy,p.r,0,Math.PI*2);
            ctx.stroke();

            ctx.fillStyle=p.color;
            ctx.beginPath();
            ctx.arc(x,y,p.size,0,Math.PI*2);
            ctx.fill();
        });

        angle+=0.01;
        requestAnimationFrame(draw);
    }

    draw();
    </script>
    </body>
    </html>
    """

    st.components.v1.html(html, height=510)
