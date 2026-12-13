import React from "react";
import {AbsoluteFill, Sequence, interpolate, useCurrentFrame} from "remotion";

const C={bg:"#07080C",gold:"#FFC247",amber:"#F49A24",hot:"#FFE08A",muted:"#9C5D22",white:"#FFF5DF"};
const clamp={extrapolateLeft:"clamp" as const,extrapolateRight:"clamp" as const};
const p=(f:number,a:number,b:number)=>interpolate(f,[a,b],[0,1],clamp);

const Backdrop:React.FC<{phase:number}> = ({phase})=>{
 const f=useCurrentFrame();
 return <g>
  <defs>
   <radialGradient id="spot"><stop offset="0%" stopColor="#F9A52B" stopOpacity=".30"/><stop offset="100%" stopColor="#F9A52B" stopOpacity="0"/></radialGradient>
   <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#120D0B"/><stop offset="100%" stopColor="#030407"/></linearGradient>
   <filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  </defs>
  <rect width="1080" height="1920" fill={C.bg}/>
  <ellipse cx={phase%2?780:330} cy="650" rx="520" ry="760" fill="url(#spot)"/>
  <path d="M0 1370Q540 1260 1080 1370V1920H0Z" fill="url(#floor)"/>
  {Array.from({length:38},(_,i)=>{const x=(i*193+phase*67)%1080;const y=(i*317+Math.floor(f*1.3)*(i%3+1))%1510;return <circle key={i} cx={x} cy={y} r={i%7===0?4:2} fill={C.hot} opacity={.12+((i*7)%10)/30}/>})}
 </g>
};

const Figure:React.FC<{x:number;y:number;scale?:number;shadow?:boolean;pose?:number}> = ({x,y,scale=1,shadow=false,pose=0})=>{
 const f=useCurrentFrame();const bob=Math.sin(f/12)*4;const arm=interpolate(f,[0,24,48,72],[0,-25,18,0],clamp);
 const stroke=shadow?C.muted:C.gold;
 return <g transform={`translate(${x} ${y+bob}) scale(${scale})`} fill="none" stroke={stroke} strokeWidth="12" strokeLinecap="round" strokeLinejoin="round" filter="url(#glow)">
  <ellipse cx="0" cy="690" rx="118" ry="20" fill={C.amber} opacity=".15" stroke="none"/>
  <circle cx="0" cy="115" r="84" fill="#120D0A" strokeWidth="13"/>
  <path d="M-48 95Q-25 74-5 95M12 95Q34 74 53 95" strokeWidth="8"/>
  <circle cx="-27" cy="125" r="7" fill={stroke} stroke="none"/><circle cx="29" cy="125" r="7" fill={stroke} stroke="none"/>
  <path d={pose===2?"M-25 157Q0 178 25 157":"M-22 162Q0 147 22 162"} strokeWidth="7"/>
  <path d="M-68 220L-88 455L-65 555L-95 675M68 220L88 455L65 555L95 675" strokeWidth="17"/>
  <path d="M-68 230Q0 200 68 230L83 445Q0 490-83 445Z" fill="#170F09"/>
  <path d={`M-65 270Q-140 ${330+arm} -160 ${410+arm}M65 270Q140 ${330-arm} 160 ${410-arm}`} strokeWidth="20"/>
  <path d="M-160 410l-15 35m15-35l25 10M160 410l15 35m-15-35l-25 10" strokeWidth="12"/>
  <path d="M-65 555L-95 675M65 555L95 675" strokeWidth="19"/>
 </g>
};

const Chain:React.FC<{x:number;y:number;count:number;delay:number}> = ({x,y,count,delay})=>{
 const f=useCurrentFrame();return <g opacity={p(f,delay,delay+35)} transform={`translate(${x} ${y}) rotate(${Math.sin(f/14)*5})`} fill="none" stroke={C.amber} strokeWidth="12" filter="url(#glow)">
  {Array.from({length:count},(_,i)=><ellipse key={i} cx={i*42} cy="0" rx="25" ry="13" transform={`rotate(${i%2?55:-55} ${i*42} 0)`}/>)}
 </g>
};

const Money:React.FC<{x:number;y:number;delay:number;label:string}> = ({x,y,delay,label})=>{
 const f=useCurrentFrame();const a=p(f,delay,delay+25);const dy=interpolate(f,[delay,delay+25],[90,0],clamp);
 return <g transform={`translate(${x} ${y+dy}) rotate(-12)`} opacity={a} filter="url(#glow)">
  <rect x="-92" y="-53" width="184" height="106" rx="8" fill="#1D1308" stroke={C.gold} strokeWidth="7"/>
  <rect x="-77" y="-39" width="154" height="78" rx="5" fill="none" stroke={C.muted} strokeWidth="3"/>
  <circle r="24" fill="none" stroke={C.gold} strokeWidth="5"/>
  <text y="10" textAnchor="middle" fill={C.hot} fontSize="28" fontWeight="900">{label}</text>
 </g>
};

const Scene:React.FC<{phase:number}> = ({phase})=>{
 const f=useCurrentFrame();
 const titles=["THE PAYCHECK COLLAR","THE INVISIBLE CAGE","WIN THE INNER BATTLE","TAKE COMMAND","BUILD YOUR FREEDOM"];
 const lines=[
  ["YOU WERE PROMISED FREEDOM.","BUT YOUR PAYCHECK HAS A COLLAR."],
  ["THE TRAP IS NOT JUST FINANCIAL.","IT IS PSYCHOLOGICAL."],
  ["YOUR IMPULSES ARE NOT YOUR COMMANDER.","TAKE BACK THE DECISION."],
  ["DISCIPLINE IS NOT PUNISHMENT.","IT IS SELF-RESPECT IN ACTION."],
  ["BUILD ASSETS. BUILD OPTIONS.","BUILD A LIFE YOU CONTROL."]
 ];
 return <AbsoluteFill>
  <svg viewBox="0 0 1080 1920" style={{position:"absolute",inset:0,width:"100%",height:"100%"}}>
   <Backdrop phase={phase}/>
   <g opacity={p(f,0,25)}>
    <text x="540" y="155" textAnchor="middle" fontSize="28" letterSpacing="8" fontWeight="900" fill={C.amber}>THE FINANCE CAMPUS</text>
    <text x="540" y="260" textAnchor="middle" fontSize="54" fontWeight="900" fill={C.white}>{titles[phase]}</text>
   </g>
   {phase===0&&<g><Figure x={390} y={610}/><Chain x={460} y={900} count={7} delay={28}/><Money x={770} y={710} delay={50} label="PAY"/><Money x={770} y={950} delay={110} label="BILLS"/></g>}
   {phase===1&&<g>
    <g opacity={p(f,0,35)} fill="none" stroke={C.muted} strokeWidth="15" filter="url(#glow)">
     <path d="M210 570V1190Q540 1250 870 1190V570Q540 500 210 570Z"/>
     {[290,390,490,590,690,790].map(x=><path key={x} d={`M${x} 550V1210`}/>)}
    </g>
    <Figure x={540} y={610} scale={.92}/><Money x={290} y={1040} delay={80} label="RENT"/><Money x={790} y={1040} delay={140} label="DEBT"/>
   </g>}
   {phase===2&&<g>
    <Figure x={360} y={610} scale={.95}/><Figure x={770} y={660} scale={.76} shadow pose={2}/>
    <path d="M690 850Q560 780 485 850" stroke={C.muted} strokeWidth="12" fill="none" strokeDasharray="18 18" filter="url(#glow)"/>
    <rect x="635" y="1080" width="260" height="130" rx="18" fill="#140D08" stroke={C.gold} strokeWidth="7" filter="url(#glow)"/>
    <text x="765" y="1160" textAnchor="middle" fill={C.hot} fontSize="34" fontWeight="900">BUY NOW</text>
   </g>}
   {phase===3&&<g>
    <Figure x={540} y={600} scale={1.05} pose={2}/><Chain x={280} y={1080} count={7} delay={0}/>
    <path d="M230 1080L850 1080" stroke={C.hot} strokeWidth="8" opacity={p(f,180,220)} filter="url(#glow)"/>
    <path d="M540 1080L500 1030M540 1080L580 1030" stroke={C.hot} strokeWidth="13" opacity={p(f,220,245)}/>
   </g>}
   {phase===4&&<g>
    <Figure x={540} y={600} scale={1.08} pose={2}/>
    {[0,1,2,3,4].map(i=><g key={i} opacity={p(f,50+i*80,80+i*80)} transform={`translate(${250+i*145} ${1290-i*130})`}>
     <path d="M-55 40V-70H55V40Z" fill="#1B1008" stroke={C.amber} strokeWidth="7"/><circle cy="-95" r="14" fill={C.hot} filter="url(#glow)"/>
    </g>)}
    <path d="M210 1220Q480 980 870 650" fill="none" stroke={C.hot} strokeWidth="10" strokeDasharray="18 20" opacity={p(f,120,260)} filter="url(#glow)"/>
   </g>}
  </svg>
  <div style={{position:"absolute",bottom:185,left:48,right:48,textAlign:"center",fontFamily:"Arial,sans-serif",fontWeight:900,lineHeight:1.25,textShadow:"0 0 18px rgba(244,154,36,.45)"}}>
   <div style={{fontSize:35,color:C.white,letterSpacing:1}}>{lines[phase][0]}</div>
   <div style={{fontSize:39,color:C.gold,marginTop:16,letterSpacing:1}}>{lines[phase][1]}</div>
  </div>
 </AbsoluteFill>
};

export const PsychologicalFinanceStory:React.FC=()=>(
 <AbsoluteFill style={{background:C.bg}}>
  <Sequence from={0} durationInFrames={900}><Scene phase={0}/></Sequence>
  <Sequence from={900} durationInFrames={900}><Scene phase={1}/></Sequence>
  <Sequence from={1800} durationInFrames={900}><Scene phase={2}/></Sequence>
  <Sequence from={2700} durationInFrames={900}><Scene phase={3}/></Sequence>
  <Sequence from={3600} durationInFrames={900}>
   <Scene phase={4}/>
   <Sequence from={760} durationInFrames={140}>
    <AbsoluteFill style={{background:"rgba(7,8,12,.97)",justifyContent:"center",alignItems:"center",padding:90,textAlign:"center",fontFamily:"Arial",color:C.white}}>
     <div style={{fontSize:50,fontWeight:900,color:C.gold,letterSpacing:4}}>THE FINANCE CAMPUS</div>
     <div style={{fontSize:32,lineHeight:1.5,marginTop:55}}>Educational content only. Not personalized financial, investment, tax or legal advice. Consult a qualified professional about your circumstances.</div>
    </AbsoluteFill>
   </Sequence>
  </Sequence>
 </AbsoluteFill>
);
