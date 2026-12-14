import React from "react";
import {
  AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame,
} from "remotion";

type CaptionCue = { start_seconds: number; end_seconds: number; text: string };
type Action = {
  type: string; x?: number; y?: number; width?: number; height?: number;
  cx?: number; cy?: number; r?: number; x1?: number; y1?: number; x2?: number; y2?: number;
  text?: string; color?: string; label?: string; pose?: string; expression?: string;
  start_frame?: number; draw_frames?: number;
  motion?: { from_x: number; from_y: number; to_x: number; to_y: number; start_frame: number; end_frame: number };
  interaction_target?: { x: number; y: number };
  interaction_animation?: { start_frame: number; end_frame: number };
};
type SceneTrack = {
  id: string; start_frame: number; duration_frames: number;
  narration: string; actions: Action[];
};
type Manifest = {
  schema_version: number; fps: number; width: number; height: number;
  coordinate_width: number; coordinate_height: number;
  duration_frames: number; scenes: SceneTrack[]; captions: CaptionCue[];
};
type Props = { manifest: Manifest; audioSrc: string };

const GOLD = "#FFC247";
const AMBER = "#F49A24";
const HOT = "#FFE08A";
const CREAM = "#FFF5DF";
const DARK = "#07080C";
const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };

const Character: React.FC<{ action: Action; frame: number; progress: number }> = ({ action, frame, progress }) => {
  const x = action.x ?? 100, y = action.y ?? 100;
  const width = action.width ?? 240, height = action.height ?? 440;
  const motion = action.motion;
  const move = motion
    ? interpolate(frame, [motion.start_frame, motion.end_frame], [0, 1], clamp)
    : 0;
  const px = motion ? motion.from_x + (motion.to_x - motion.from_x) * move : x;
  const py = motion ? motion.from_y + (motion.to_y - motion.from_y) * move : y;
  const local = frame - (action.start_frame ?? 0);
  const gesture = Math.sin(Math.max(0, local) / 13) * 7;
  const relieved = ["relieved", "determined", "celebrating", "confident"].includes(action.pose ?? "");
  const worried = ["worried", "overwhelmed", "concerned", "anxious"].includes(action.pose ?? "") ||
    ["worried", "concerned", "anxious"].includes(action.expression ?? "");
  const handTarget = action.interaction_target;
  const reachTrack = action.interaction_animation;
  const reachProgress = reachTrack ? interpolate(frame, [reachTrack.start_frame, reachTrack.end_frame], [0, 1], clamp) : 1;
  const finalX = handTarget ? (handTarget.x - px) / width * 220 : 165;
  const finalY = handTarget ? (handTarget.y - py) / height * 420 : 235 + gesture;
  const targetX = 165 + (finalX - 165) * reachProgress;
  const targetY = 300 + (finalY - 300) * reachProgress;
  return (
    <g transform={`translate(${px} ${py}) scale(${width / 220} ${height / 420})`} opacity={progress}>
      <ellipse cx="110" cy="405" rx="82" ry="12" fill={AMBER} opacity=".22"/>
      <path d="M68 214 Q110 192 152 214 L169 330 L145 378 L75 378 L51 330Z"
        fill="#17100B" stroke={GOLD} strokeWidth="7" strokeLinejoin="round"/>
      <path d="M84 224 L110 255 L136 224 L127 350 L93 350Z" fill="#4A2B12" stroke={AMBER} strokeWidth="4"/>
      <path d="M75 365 L65 402 L99 402 L110 365 L126 365 L139 402 L174 402 L145 350"
        fill="#100C0A" stroke={GOLD} strokeWidth="7" strokeLinejoin="round"/>
      <path d={`M68 235 Q35 265 48 310 L${Math.max(10, targetX)} ${Math.min(350, targetY)}`}
        fill="none" stroke={GOLD} strokeWidth="17" strokeLinecap="round"/>
      <path d={`M152 235 Q185 260 178 300 L${Math.min(210, targetX + 8)} ${Math.min(350, targetY + 8)}`}
        fill="none" stroke={GOLD} strokeWidth="17" strokeLinecap="round"/>
      <path d="M48 310 l-10 12 m10 -12 l14 2 M178 300 l-9 12 m9 -12 l13 2"
        fill="none" stroke={HOT} strokeWidth="8" strokeLinecap="round"/>
      <circle cx="110" cy="126" r="78" fill="#21150D" stroke={GOLD} strokeWidth="8"/>
      <path d="M37 116 Q40 42 108 44 Q174 40 185 112 Q148 78 110 84 Q69 84 37 116Z"
        fill="#100C0A" stroke={AMBER} strokeWidth="5"/>
      <path d={worried ? "M70 119 Q85 105 99 119 M122 119 Q137 105 151 119" : "M70 118 Q85 124 99 118 M122 118 Q137 124 151 118"}
        fill="none" stroke={HOT} strokeWidth="6" strokeLinecap="round"/>
      <circle cx="86" cy="139" r="6" fill={HOT}/><circle cx="137" cy="139" r="6" fill={HOT}/>
      <path d={worried ? "M91 173 Q110 153 129 173" : relieved ? "M88 162 Q110 190 132 162" : "M92 170 Q110 179 128 170"}
        fill="none" stroke={HOT} strokeWidth="6" strokeLinecap="round"/>
      {worried && <path d="M48 145 Q35 160 49 174" fill="none" stroke={AMBER} strokeWidth="5"/>}
      {relieved && <path d="M28 82 L12 67 M192 82 L208 67" stroke={HOT} strokeWidth="6" strokeLinecap="round"/>}
    </g>
  );
};

const Prop: React.FC<{ action: Action; frame: number }> = ({ action, frame }) => {
  const x = action.x ?? action.cx ?? action.x1 ?? 0;
  const y = action.y ?? action.cy ?? action.y1 ?? 0;
  const w = action.width ?? 150, h = action.height ?? 100;
  const color = action.color === "gold" ? GOLD : action.color === "white" ? CREAM : AMBER;
  const motion = action.motion;
  const move = motion ? interpolate(frame, [motion.start_frame, motion.end_frame], [0, 1], clamp) : 0;
  const tx = motion ? motion.from_x + (motion.to_x - motion.from_x) * move : x;
  const ty = motion ? motion.from_y + (motion.to_y - motion.from_y) * move : y;
  if (action.type === "text") {
    return <text x={x} y={y} fill={color} fontSize={Math.max(24, Math.min(48, w / 7))}
      fontWeight="900" textAnchor="middle">{action.text}</text>;
  }
  if (action.type === "line" || action.type === "arrow") {
    const progress = interpolate(frame, [action.start_frame ?? 0, (action.start_frame ?? 0) + (action.draw_frames ?? 18)], [0, 1], clamp);
    const x2 = action.x1! + (action.x2! - action.x1!) * progress;
    const y2 = action.y1! + (action.y2! - action.y1!) * progress;
    return <g stroke={color} strokeWidth="9" strokeLinecap="round" fill="none">
      <path d={`M${action.x1} ${action.y1} L${x2} ${y2}`}/>
      {action.type === "arrow" && progress > .85 && <path d={`M${x2-20} ${y2-14} L${x2} ${y2} L${x2-20} ${y2+14}`}/>}
    </g>;
  }
  if (action.type === "circle" || action.type === "coin") {
    const radius = action.r ?? Math.min(w, h) / 2;
    return <g transform={`translate(${tx} ${ty})`} stroke={GOLD} strokeWidth="7" fill="#241607">
      <circle r={radius || 30} fill={color}/>
      <circle r={Math.max(8, (radius || 30) * .55)} fill="none" stroke={CREAM} strokeWidth="4"/>
    </g>;
  }
  if (action.type === "person") return null;
  if (action.type === "wallet" || action.type === "money_note" || action.type === "bank") {
    return <g transform={`translate(${tx} ${ty})`} stroke={GOLD} strokeWidth="7" fill="#201407">
      <rect width={w} height={h} rx="16" fill="#1A120B"/>
      <rect x="12" y="12" width={w-24} height={h-24} rx="10" fill="none" stroke={AMBER} strokeWidth="3"/>
      <circle cx={w/2} cy={h/2} r={Math.min(w,h)*.18} fill={color} stroke={GOLD}/>
      <text x={w/2} y={h/2+10} textAnchor="middle" fontSize={Math.min(38,h*.35)} fill={DARK} stroke="none" fontWeight="900">{action.label ?? (action.type === "bank" ? "BANK" : "CASH")}</text>
    </g>;
  }
  if (action.type === "savings_jar") {
    return <g transform={`translate(${tx} ${ty})`} stroke={GOLD} strokeWidth="8" fill="#211609">
      <path d={`M${w*.3} 0 H${w*.7} V${h*.12} Q${w*.9} ${h*.2} ${w*.88} ${h*.42} L${w*.82} ${h*.94} Q${w*.5} ${h*1.08} ${w*.18} ${h*.94} L${w*.12} ${h*.42} Q${w*.1} ${h*.2} ${w*.3} ${h*.12}Z`} fill="#251809"/>
      <path d={`M${w*.25} ${h*.55} Q${w*.5} ${h*.45} ${w*.75} ${h*.55}`} fill="none" stroke={AMBER} strokeWidth="5"/>
      <text x={w/2} y={h*.8} textAnchor="middle" fontSize="22" fill={HOT} stroke="none" fontWeight="900">SAVE</text>
    </g>;
  }
  if (action.type === "house") {
    return <g transform={`translate(${tx} ${ty})`} stroke={GOLD} strokeWidth="8" fill="#211609">
      <path d={`M0 ${h*.38} L${w/2} 0 L${w} ${h*.38} V${h} H0Z`} fill="#1B130D"/>
      <rect x={w*.4} y={h*.6} width={w*.2} height={h*.4} fill={AMBER}/>
      <rect x={w*.12} y={h*.48} width={w*.2} height={h*.2} fill={color}/>
    </g>;
  }
  if (action.type === "shield") {
    return <path d={`M${x+w/2} ${y} L${x+w} ${y+h*.2} L${x+w*.88} ${y+h*.75} L${x+w/2} ${y+h} L${x+w*.12} ${y+h*.75} L${x} ${y+h*.2}Z`}
      fill="#211609" stroke={GOLD} strokeWidth="8"/>;
  }
  if (action.type === "phone" || action.type === "calendar" || action.type === "basket" || action.type === "chart" || action.type === "rect") {
    return <g transform={`translate(${tx} ${ty})`} stroke={GOLD} strokeWidth="7" fill="#201407">
      <rect width={w} height={h} rx={action.type === "phone" ? 22 : 8} fill="#201407"/>
      <path d={`M${w*.18} ${h*.3} H${w*.82} M${w*.18} ${h*.48} H${w*.72} M${w*.18} ${h*.66} H${w*.6}`} stroke={color} strokeWidth="5" fill="none"/>
    </g>;
  }
  return <g transform={`translate(${tx} ${ty})`} opacity=".95" stroke={GOLD} strokeWidth="7" fill="none">
    <rect width={w} height={h} rx="10"/><path d={`M15 25 H${w-15} M15 50 H${w-15}`}/>
  </g>;
};

const ActionLayer: React.FC<{ action: Action }> = ({ action }) => {
  const frame = useCurrentFrame();
  const start = action.start_frame ?? 0;
  const duration = action.draw_frames ?? 18;
  const reveal = interpolate(frame, [start, start + duration], [0, 1], clamp);
  return action.type === "person"
    ? <Character action={action} frame={frame} progress={reveal}/>
    : <g opacity={reveal}><Prop action={action} frame={frame}/></g>;
};

const SceneTrackView: React.FC<{ scene: SceneTrack; coordinateWidth: number; coordinateHeight: number; fps: number }> = ({ scene, coordinateWidth, coordinateHeight, fps }) => {
  const frame = useCurrentFrame();
  const flicker = 0.94 + Math.sin(frame / 19) * 0.025;
  const fadeIn = interpolate(frame, [0, 12], [0, 1], clamp);
  const fadeOut = interpolate(frame, [scene.duration_frames - 12, scene.duration_frames], [1, 0], clamp);
  // Hard visual reframing every two seconds prevents long, unchanging shots.
  // These original camera setups cycle through wide, character, prop and
  // counter-shot framings while the underlying character performance continues.
  const shotIndex = Math.floor(frame / Math.max(1, fps * 2)) % 4;
  const zoom = [1, 1.16, 1.24, 1.10][shotIndex];
  const focusX = [0.5, 0.34, 0.68, 0.5][shotIndex];
  const focusY = [0.46, 0.34, 0.62, 0.48][shotIndex];
  const cameraX = (1 - zoom) * coordinateWidth * focusX;
  const cameraY = (1 - zoom) * coordinateHeight * focusY;
  return <AbsoluteFill style={{ opacity: Math.min(fadeIn, fadeOut) }}>
    <svg viewBox={`0 0 ${coordinateWidth} ${coordinateHeight}`} preserveAspectRatio="xMidYMid meet"
      style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }}>
      <defs>
        <radialGradient id="scene-glow"><stop offset="0%" stopColor={GOLD} stopOpacity=".25"/><stop offset="100%" stopColor={GOLD} stopOpacity="0"/></radialGradient>
        <linearGradient id="scene-floor" x1="0" y1="0" x2="0" y2="1"><stop stopColor="#17100B"/><stop offset="100%" stopColor={DARK}/></linearGradient>
      </defs>
      <rect width={coordinateWidth} height={coordinateHeight} fill={DARK}/>
      <ellipse cx={coordinateWidth / 2} cy={coordinateHeight * .42} rx={coordinateWidth * .55} ry={coordinateHeight * .5} fill="url(#scene-glow)" opacity={flicker}/>
      <path d={`M0 ${coordinateHeight * .74} Q${coordinateWidth / 2} ${coordinateHeight * .68} ${coordinateWidth} ${coordinateHeight * .74} V${coordinateHeight} H0Z`} fill="url(#scene-floor)"/>
      <g transform={`translate(${cameraX} ${cameraY}) scale(${zoom})`}>
        {scene.actions.map((action, index) => <ActionLayer key={index} action={action}/>)}
      </g>
    </svg>
  </AbsoluteFill>;
};

const Captions: React.FC<{ cues: CaptionCue[]; fps: number }> = ({ cues, fps }) => {
  const frame = useCurrentFrame();
  const seconds = frame / fps;
  const activeIndex = cues.findIndex((item) =>
    seconds >= item.start_seconds && seconds < item.end_seconds
  );
  if (activeIndex < 0) return null;

  // Keep the visible phrase short (three words maximum), but retain an
  // independent timing window for every word so the highlight follows speech.
  const groupStart = Math.floor(activeIndex / 3) * 3;
  const visible = cues.slice(groupStart, groupStart + 3);
  return (
    <div style={{
      position: "absolute", left: "7%", right: "7%", bottom: "8%",
      display: "flex", justifyContent: "center", alignItems: "center",
      flexWrap: "wrap", gap: 12, padding: "12px 18px",
      fontFamily: "Arial, sans-serif", fontSize: 42, lineHeight: 1.15,
      fontWeight: 900, textAlign: "center",
      textShadow: "0 2px 12px rgba(244,154,36,.45)",
    }}>
      {visible.map((word, offset) => {
        const index = groupStart + offset;
        const active = index === activeIndex;
        return (
          <span key={index} style={{
            color: active ? DARK : CREAM,
            background: active ? GOLD : "rgba(7,8,12,.82)",
            borderRadius: 9, padding: "5px 10px",
            boxShadow: active ? "0 0 18px rgba(255,194,71,.5)" : "none",
          }}>{word.text}</span>
        );
      })}
    </div>
  );
};

export const NarratedProduction: React.FC<Props> = ({ manifest, audioSrc }) => (
  <AbsoluteFill style={{ background: DARK }}>
    {manifest.scenes.map((scene) => (
      <Sequence key={scene.id} from={scene.start_frame} durationInFrames={scene.duration_frames}>
        <SceneTrackView scene={scene} coordinateWidth={manifest.coordinate_width} coordinateHeight={manifest.coordinate_height} fps={manifest.fps}/>
      </Sequence>
    ))}
    <Audio src={staticFile(audioSrc)} />
    <Captions cues={manifest.captions} fps={manifest.fps}/>
  </AbsoluteFill>
);
