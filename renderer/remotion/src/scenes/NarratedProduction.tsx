import React from "react";
import {
  AbsoluteFill, Audio, Easing, Sequence, interpolate, staticFile, useCurrentFrame,
} from "remotion";

type CaptionCue = { start_seconds: number; end_seconds: number; text: string };
type GestureBeat = {
  start_frame: number; peak_frame: number; return_start_frame: number; end_frame: number;
  target_x: number; target_y: number; gesture?: string;
};
type Motion = { from_x: number; from_y: number; to_x: number; to_y: number; start_frame: number; end_frame: number };
type Action = {
  type: string; visible?: boolean; trouser_color?: string; layer?: string; x?: number; y?: number; width?: number; height?: number;
  cx?: number; cy?: number; r?: number; x1?: number; y1?: number; x2?: number; y2?: number;
  text?: string; font_size?: number; color?: string; label?: string; pose?: string; expression?: string;
  fill?: boolean; start_frame?: number; end_frame?: number; draw_frames?: number; motion?: Motion;
  character_id?: string; skin_tone?: string; hair_color?: string; hair_style?: string; accessory?: string; outfit_color?: string; interaction?: string;
  interaction_target?: { x: number; y: number };
  interaction_animation?: { start_frame: number; end_frame: number; return_start_frame?: number; return_end_frame?: number };
  gesture_beats?: GestureBeat[];
  walk_cycle?: { start_frame: number; end_frame: number; cycle_frames: number; stride: number };
  idle_animation?: { start_frame: number; end_frame: number; cycle_frames: number; phase_frames?: number; amplitude?: number };
};
type CameraBeat = { frame: number; focus_x: number; focus_y: number; zoom: number };
type SceneTrack = {
  id: string; start_frame: number; duration_frames: number;
  narration: string; visual_intent?: string; environment?: string; actions: Action[];
  camera_beats?: CameraBeat[];
};
type Manifest = {
  schema_version: number; fps: number; width: number; height: number;
  coordinate_width: number; coordinate_height: number;
  duration_frames: number; scenes: SceneTrack[]; captions: CaptionCue[];
};
type Props = { manifest: Manifest; audioSrc: string };

const INK = "#263746";
const WHITE = "#FFFFFF";
const YELLOW = "#FFD34E";
const CORAL = "#F47762";
const TEAL = "#28A7A0";
const BLUE = "#3977B8";
const NAVY = "#243E68";
const CREAM = "#FFF7E8";
const LAVENDER = "#D8D3F0";
const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };

const colors: Record<string, string> = {
  navy: NAVY, blue: BLUE, teal: TEAL, coral: CORAL,
  yellow: YELLOW, lavender: LAVENDER, cream: CREAM, white: WHITE, ink: INK,
};
const colorOf = (name?: string, fallback = YELLOW) => colors[name ?? ""] ?? fallback;

const Character: React.FC<{ action: Action; frame: number; progress: number }> = ({ action, frame, progress }) => {
  if (action.visible === false) return null;
  const x = action.x ?? 100, y = action.y ?? 100;
  const width = action.width ?? 240, height = action.height ?? 440;
  const local = Math.max(0, frame - (action.start_frame ?? 0));
  const idle = action.idle_animation;
  const idleFrame = idle ? Math.max(0, frame - idle.start_frame + (idle.phase_frames ?? 0)) : 0;
  const idleActive = Boolean(idle && frame >= idle.start_frame && frame <= idle.end_frame);
  const idleBob = idleActive && idle ? Math.sin((idleFrame / Math.max(1, idle.cycle_frames)) * Math.PI * 2) * (idle.amplitude ?? 5) : 0;
  const bob = Math.sin(local / 8) * 2 + idleBob;
  const characterMotion = action.motion;
  const motionProgress = characterMotion
    ? interpolate(frame, [characterMotion.start_frame, characterMotion.end_frame], [0, 1], clamp)
    : 0;
  const characterX = characterMotion
    ? characterMotion.from_x + (characterMotion.to_x - characterMotion.from_x) * motionProgress
    : x;
  const characterY = characterMotion
    ? characterMotion.from_y + (characterMotion.to_y - characterMotion.from_y) * motionProgress
    : y;
  const walk = action.walk_cycle
    ? interpolate(frame, [action.walk_cycle.start_frame, action.walk_cycle.end_frame], [0, 1], clamp)
    : 0;
  const walking = Boolean(action.walk_cycle) && frame >= (action.walk_cycle?.start_frame ?? Infinity) &&
    frame <= (action.walk_cycle?.end_frame ?? -Infinity);
  const legSwing = walking ? Math.sin(walk * Math.PI * 2 * 2) * 13 : 0;
  const outfit = action.outfit_color ?? "#FFFFFF";
  const trousers = action.trouser_color ?? "#243E68";
  const skin = action.skin_tone ?? "#9B8174";
  const hair = action.hair_color ?? "#463C37";
  const hairStyle = action.hair_style ?? "short";
  const worried = ["worried", "overwhelmed", "concerned", "anxious"].includes(action.pose ?? "") ||
    ["worried", "concerned", "anxious"].includes(action.expression ?? "");
  const happy = ["relieved", "determined", "celebrating", "confident"].includes(action.pose ?? "");
  const thinking = ["thinking", "confused"].includes(action.pose ?? "") || action.expression === "thinking";
  const shocked = ["surprised", "shocked", "overwhelmed"].includes(action.pose ?? "") || action.expression === "surprised";
  const determined = ["determined", "confident"].includes(action.pose ?? "") || action.expression === "determined";
  const mouthPath = worried ? "M88 164 Q110 145 132 164"
    : shocked ? "M100 151 Q110 174 120 151"
    : thinking ? "M94 163 Q110 157 126 163"
    : happy ? "M82 151 Q110 187 138 151"
    : determined ? "M91 160 H129"
    : "M91 163 Q110 170 129 163";
  const browPath = worried ? "M66 101 Q82 87 98 101 M123 101 Q140 87 155 101"
    : shocked ? "M66 91 Q82 78 98 91 M123 91 Q140 78 155 91"
    : determined ? "M66 102 L98 96 M123 96 L155 102"
    : thinking ? "M66 99 Q82 94 98 101 M123 101 Q140 94 155 99"
    : "M66 100 Q82 108 98 100 M123 100 Q140 108 155 100";
  const target = action.interaction_target;
  const activeGesture = action.gesture_beats?.find(
    (beat) => frame >= beat.start_frame && frame <= beat.end_frame,
  );
  const gestureTarget = activeGesture
    ? { x: activeGesture.target_x, y: activeGesture.target_y }
    : target;
  const interaction = action.interaction_animation;
  const reachProgress = activeGesture
    ? interpolate(frame, [activeGesture.start_frame, activeGesture.peak_frame,
        activeGesture.return_start_frame, activeGesture.end_frame], [0, 1, 1, 0], clamp)
    : interaction
      ? interaction.return_start_frame !== undefined && interaction.return_end_frame !== undefined
        ? interpolate(frame, [interaction.start_frame, interaction.end_frame,
            interaction.return_start_frame, interaction.return_end_frame], [0, 1, 1, 0], clamp)
        : interpolate(frame, [interaction.start_frame, interaction.end_frame], [0, 1], clamp)
      : 0;
  const reaching = Boolean((gestureTarget && (activeGesture || interaction))) ||
    ["reaching", "receives_paycheck", "reaches_for_bill", "moves_money_to_savings", "deposits_money"].includes(action.pose ?? action.interaction ?? "");
  const targetIsRight = !gestureTarget || gestureTarget.x >= characterX + width * 0.5;
  const restHandX = targetIsRight ? 166 : 50;
  const handX = gestureTarget
    ? restHandX + (((gestureTarget.x - characterX) / width * 220) - restHandX) * reachProgress
    : (reaching ? 205 : 190);
  const handY = gestureTarget
    ? 300 + (((gestureTarget.y - characterY) / height * 420) - 300) * reachProgress
    : (reaching ? 245 : 300);
  const clampedHandX = Math.max(18, Math.min(245, handX));
  const clampedHandY = Math.max(70, Math.min(355, handY));
  const leftHandX = reaching && !targetIsRight ? clampedHandX : 50;
  const leftHandY = reaching && !targetIsRight ? clampedHandY : 300;
  const rightHandX = reaching && targetIsRight ? clampedHandX : 166;
  const rightHandY = reaching && targetIsRight ? clampedHandY : 300;
  // A small forward lean makes the reach read as a whole-body decision,
  // rather than an isolated arm twitch on an otherwise frozen character.
  const leanAngle = reaching ? -4.5 * reachProgress : 0;
  return (
    <g transform={`translate(${characterX} ${characterY + bob}) scale(${width / 220} ${height / 420}) rotate(${leanAngle} 110 220)`} opacity={progress} style={{ filter: "saturate(.72)" }}>
      <ellipse cx="110" cy="407" rx="77" ry="10" fill={INK} opacity=".11"/>
      {/* legs and bright trainers */}
      <path d={`M82 300 Q78 344 ${80-legSwing} 390 L${104-legSwing} 390 L119 326 L132 390 L${157+legSwing} 390 L151 300Z`}
        fill={trousers} stroke={INK} strokeWidth="4.5" strokeLinejoin="round"/>
      <path d={`M${80-legSwing} 386 Q61 390 58 404 Q61 416 105 414 L111 405 L104 390Z`}
        fill={WHITE} stroke={INK} strokeWidth="7"/>
      <path d={`M${132+legSwing} 386 Q153 390 158 404 Q156 416 174 414 L178 405 L157 390Z`}
        fill={WHITE} stroke={INK} strokeWidth="7"/>
      <path d="M70 405 H104 M145 405 H171" stroke={CORAL} strokeWidth="4" strokeLinecap="round"/>
      {/* torso, shirt and jacket */}
      <path d="M68 190 Q110 172 152 190 L166 307 Q110 329 54 307Z"
        fill={outfit} stroke={INK} strokeWidth="3.5" strokeLinejoin="round"/>
      <path d="M93 190 L110 225 L127 190 L133 309 L87 309Z" fill={CREAM} stroke={INK} strokeWidth="5"/>
      <path d="M109 225 L109 300" stroke={CORAL} strokeWidth="5"/>
      {/* arms with animated gesture/reach */}
      <path d={`M68 211 Q38 230 43 274 L${Math.max(10, leftHandX)} ${Math.min(365, leftHandY)}`}
        fill="none" stroke={outfit} strokeWidth="18" strokeLinecap="round"/>
      <path d={`M152 211 Q184 231 179 273 L${Math.min(250, rightHandX)} ${Math.min(365, rightHandY)}`}
        fill="none" stroke={outfit} strokeWidth="24" strokeLinecap="round"/>
      <path d={`M68 211 Q38 230 43 274 L${Math.max(10, leftHandX)} ${Math.min(365, leftHandY)} M152 211 Q184 231 179 273 L${Math.min(215, rightHandX)} ${Math.min(365, rightHandY)}`}
        fill="none" stroke={INK} strokeWidth="7" strokeLinecap="round"/>
      <circle cx={leftHandX} cy={leftHandY} r="15" fill={skin} stroke={INK} strokeWidth="6"/>
      <circle cx={rightHandX} cy={rightHandY} r="14" fill={skin} stroke={INK} strokeWidth="6"/>
      {/* neck and oversized expressive face */}
      <rect x="94" y="160" width="32" height="44" rx="12" fill={skin} stroke={INK} strokeWidth="6"/>
      <circle cx="110" cy="111" r="78" fill={skin} stroke={INK} strokeWidth="8"/>
      {hairStyle === "afro" ? (
        <path d="M27 112 Q10 66 42 42 Q55 8 91 26 Q123 2 151 28 Q190 21 195 65 Q210 88 190 117 Q164 69 132 73 Q91 52 55 92Z"
          fill={hair} stroke={INK} strokeWidth="7" strokeLinejoin="round"/>
      ) : hairStyle === "bun" ? (
        <g><circle cx="163" cy="38" r="27" fill={hair} stroke={INK} strokeWidth="7"/>
          <path d="M34 106 Q35 30 109 30 Q180 30 188 105 Q164 68 133 72 Q92 52 56 91Z"
            fill={hair} stroke={INK} strokeWidth="7" strokeLinejoin="round"/></g>
      ) : hairStyle === "headwrap" ? (
        <g><path d="M29 108 Q33 30 110 30 Q186 30 191 108 Q160 72 110 72 Q62 72 29 108Z"
          fill={hair} stroke={INK} strokeWidth="7" strokeLinejoin="round"/>
          <path d="M35 77 Q110 12 185 77 L177 91 Q110 44 43 91Z" fill={CORAL} stroke={INK} strokeWidth="6"/></g>
      ) : (
        <path d="M34 106 Q35 30 109 30 Q180 30 188 105 Q164 68 133 72 Q92 52 56 91Z"
          fill={hair} stroke={INK} strokeWidth="7" strokeLinejoin="round"/>
      )}
      {action.accessory === "glasses" && <g fill="none" stroke={INK} strokeWidth="6">
        <rect x="59" y="111" width="48" height="34" rx="12"/>
        <rect x="115" y="111" width="48" height="34" rx="12"/>
        <path d="M107 126 H115 M59 123 L45 118 M163 123 L177 118"/>
      </g>}
      <path d={browPath}
        fill="none" stroke={INK} strokeWidth="7" strokeLinecap="round"/>
      <ellipse cx="83" cy="124" rx="9" ry="13" fill={WHITE} stroke={INK} strokeWidth="3"/>
      <ellipse cx="138" cy="124" rx="9" ry="13" fill={WHITE} stroke={INK} strokeWidth="3"/>
      <circle cx="85" cy="126" r="4.5" fill={INK}/><circle cx="140" cy="126" r="4.5" fill={INK}/>
      <path d={mouthPath}
        fill="none" stroke={INK} strokeWidth="6" strokeLinecap="round"/>
      {worried && <path d="M49 83 L65 89 M155 89 L171 82" stroke={INK} strokeWidth="5" strokeLinecap="round"/>}
      {happy && <path d="M24 70 L12 58 M194 70 L207 58" stroke={YELLOW} strokeWidth="8" strokeLinecap="round"/>}
    </g>
  );
};

const Prop: React.FC<{ action: Action; frame: number }> = ({ action, frame }) => {
  const x = action.x ?? action.cx ?? action.x1 ?? 0;
  const y = action.y ?? action.cy ?? action.y1 ?? 0;
  const w = action.width ?? 150, h = action.height ?? 100;
  const accent = colorOf(action.color, YELLOW);
  const motion = action.motion;
  const move = motion ? interpolate(frame, [motion.start_frame, motion.end_frame], [0, 1], clamp) : 0;
  const tx = motion ? motion.from_x + (motion.to_x - motion.from_x) * move : x;
  const ty = motion ? motion.from_y + (motion.to_y - motion.from_y) * move : y;
  const outline = { stroke: INK, strokeWidth: 7, strokeLinejoin: "round" as const, strokeLinecap: "round" as const };
  if (action.type === "text") {
    return <g>
      <text x={x} y={y+5} textAnchor="start" fontFamily="Arial Black, Arial, sans-serif"
        fontSize={action.font_size ?? Math.max(28, Math.min(62, w/5))} fontWeight="900" fill={INK}
        stroke={WHITE} strokeWidth="9" paintOrder="stroke">{action.text}</text>
      <text x={x} y={y} textAnchor="start" fontFamily="Arial Black, Arial, sans-serif"
        fontSize={action.font_size ?? Math.max(28, Math.min(62, w/5))} fontWeight="900" fill={accent}
        stroke={INK} strokeWidth="3" paintOrder="stroke">{action.text}</text>
    </g>;
  }
  if (action.type === "line" || action.type === "arrow") {
    const p = interpolate(frame, [action.start_frame ?? 0, (action.start_frame ?? 0)+(action.draw_frames ?? 18)], [0,1], clamp);
    const ex = action.x1! + (action.x2! - action.x1!) * p;
    const ey = action.y1! + (action.y2! - action.y1!) * p;
    return <g fill="none" stroke={accent} strokeWidth="12" strokeLinecap="round" strokeLinejoin="round">
      <path d={`M${action.x1} ${action.y1} L${ex} ${ey}`}/>
      {action.type === "arrow" && p > .82 && <path d={`M${ex-22} ${ey-17} L${ex} ${ey} L${ex-22} ${ey+17}`} />}
    </g>;
  }
  if (action.type === "circle" || action.type === "coin") {
    const r = action.r ?? Math.min(w,h)/2;
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <circle r={r || 30} fill={YELLOW}/>
      <circle r={(r || 30)*.72} fill={CREAM} stroke={CORAL} strokeWidth="4"/>
      <circle r={(r || 30)*.22} fill={CORAL} stroke={NAVY} strokeWidth="3"/>
      <path d={`M-${(r || 30)*.12} 0 H${(r || 30)*.12}`} stroke={NAVY} strokeWidth="3" strokeLinecap="round"/>
    </g>;
  }
  if (action.type === "person" || action.type === "character") return null;
  if (action.type === "rect") {
    const fillPalette: Record<string, string> = {
      navy: "#D8EDF4", blue: "#A7DCEC", teal: "#B9DED7", coral: "#FCE0DA",
      yellow: "#FCE8A8", lavender: LAVENDER, cream: CREAM, white: WHITE, ink: "#E6E9ED",
    };
    const fill = action.fill ? (fillPalette[action.color ?? ""] ?? "#E5F3F7") : "rgba(255,255,255,.28)";
    return <rect x={tx} y={ty} width={w} height={h} rx="12" fill={fill} {...outline}/>;
  }
  if (action.type === "wallet") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <rect x="0" y={h*.22} width={w} height={h*.72} rx="22" fill="#E96D5B"/>
      <path d={`M0 ${h*.42} Q${w*.45} ${h*.12} ${w} ${h*.4}`} fill="#FF9A70" stroke={INK} strokeWidth="7"/>
      <rect x={w*.58} y={h*.48} width={w*.42} height={h*.28} rx="13" fill="#F8C64D"/>
      <circle cx={w*.78} cy={h*.62} r="7" fill={INK} stroke="none"/>
    </g>;
  }
  if (action.type === "money_note") {
    return <g transform={`translate(${tx} ${ty}) rotate(-5 ${w/2} ${h/2})`} {...outline}>
      <rect width={w} height={h} rx="10" fill={TEAL}/>
      <rect x="9" y="9" width={w-18} height={h-18} rx="7" fill="none" stroke={NAVY} strokeWidth="4"/>
      <circle cx={w/2} cy={h/2} r={Math.min(w,h)*.23} fill={CREAM} stroke={NAVY} strokeWidth="4"/>
      <text x={w/2} y={h/2+9} textAnchor="middle" fontSize={Math.min(28,h*.22)} fontWeight="900" fill={NAVY} stroke="none">MONEY</text>
    </g>;
  }
  if (action.type === "savings_jar") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <rect x={w*.27} y="0" width={w*.46} height={h*.14} rx="7" fill="#EFAF3C"/>
      <path d={`M${w*.18} ${h*.15} Q${w*.08} ${h*.25} ${w*.12} ${h*.44} L${w*.18} ${h*.91} Q${w*.5} ${h*1.06} ${w*.82} ${h*.91} L${w*.88} ${h*.44} Q${w*.92} ${h*.25} ${w*.82} ${h*.15}Z`} fill="#A8E4DF" fillOpacity=".88"/>
      <path d={`M${w*.24} ${h*.62} Q${w*.5} ${h*.52} ${w*.76} ${h*.62}`} fill="none" stroke="#329C91" strokeWidth="5"/>
      <text x={w/2} y={h*.82} textAnchor="middle" fontSize={Math.max(16,h*.15)} fontWeight="900" fill="#21776F" stroke="none">SAVE</text>
      <path d={`M${w*.42} ${h*.18} V${h*.26}`} stroke="#329C91" strokeWidth="5"/>
    </g>;
  }
  if (action.type === "house") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <path d={`M-8 ${h*.4} L${w/2} 0 L${w+8} ${h*.4}`} fill="none" stroke="#D96A55" strokeWidth="20"/>
      <path d={`M${w*.1} ${h*.35} V${h} H${w*.9} V${h*.35}Z`} fill="#F7D99A"/>
      <rect x={w*.42} y={h*.61} width={w*.2} height={h*.39} fill="#9B654B"/>
      <rect x={w*.18} y={h*.49} width={w*.18} height={h*.18} fill="#8DD4E6"/>
      <rect x={w*.67} y={h*.49} width={w*.16} height={h*.18} fill="#8DD4E6"/>
    </g>;
  }
  if (action.type === "phone") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <rect width={w} height={h} rx="24" fill="#273A59"/>
      <rect x={w*.09} y={h*.1} width={w*.82} height={h*.78} rx="12" fill="#A7E4EF" stroke="#172B45" strokeWidth="4"/>
      <rect x={w*.19} y={h*.25} width={w*.62} height={h*.12} rx="6" fill={CORAL} stroke="none"/>
      <rect x={w*.19} y={h*.45} width={w*.62} height={h*.08} rx="5" fill={WHITE} stroke="none"/>
      <rect x={w*.19} y={h*.6} width={w*.44} height={h*.08} rx="5" fill={WHITE} stroke="none"/>
      <circle cx={w/2} cy={h*.94} r="5" fill={WHITE} stroke="none"/>
    </g>;
  }
  if (action.type === "bank") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <path d={`M0 ${h*.3} L${w/2} 0 L${w} ${h*.3}Z`} fill="#F5C34B"/>
      <rect x="5" y={h*.3} width={w-10} height={h*.64} fill="#F7F3E8"/>
      {[.2,.4,.6,.8].map((v)=><rect key={v} x={w*v-7} y={h*.38} width="14" height={h*.48} rx="4" fill="#5E9BC1" stroke={INK} strokeWidth="3"/>)}
      <rect x="0" y={h*.9} width={w} height={h*.1} fill="#FFD34E"/>
    </g>;
  }
  if (action.type === "shield") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <path d={`M${w/2} 0 L${w} ${h*.18} L${w*.88} ${h*.68} Q${w/2} ${h*1.08} ${w*.12} ${h*.68} L0 ${h*.18}Z`} fill="#68BFC2"/>
      <path d={`M${w*.27} ${h*.5} L${w*.43} ${h*.66} L${w*.75} ${h*.32}`} fill="none" stroke={WHITE} strokeWidth="12"/>
    </g>;
  }
  if (action.type === "calendar") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <rect x="0" y={h*.1} width={w} height={h*.9} rx="12" fill="#FFF8E9"/>
      <path d={`M0 ${h*.34} H${w}`} stroke={CORAL} strokeWidth="18"/>
      <path d={`M${w*.25} 0 V${h*.22} M${w*.75} 0 V${h*.22}`} stroke={INK} strokeWidth="8"/>
      <text x={w/2} y={h*.75} textAnchor="middle" fontSize={Math.min(44,h*.38)} fontWeight="900" fill={BLUE} stroke="none">DUE</text>
    </g>;
  }
  if (action.type === "chart") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <rect width={w} height={h} rx="10" fill="#FFF9EA"/>
      <path d={`M${w*.12} ${h*.82} L${w*.34} ${h*.62} L${w*.52} ${h*.68} L${w*.83} ${h*.25}`} fill="none" stroke={TEAL} strokeWidth="12"/>
      <path d={`M${w*.72} ${h*.27} L${w*.84} ${h*.22} L${w*.82} ${h*.38}`} fill="none" stroke={CORAL} strokeWidth="8"/>
    </g>;
  }
  if (action.type === "electricity") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <path d={`M${w*.56} 0 L${w*.22} ${h*.52} H${w*.45} L${w*.34} ${h} L${w*.82} ${h*.38} H${w*.58}Z`} fill="#FFD34E"/>
      <circle cx={w*.5} cy={h*.5} r={Math.min(w,h)*.48} fill="none" stroke="#F47762" strokeWidth="7"/>
    </g>;
  }
  if (action.type === "transport") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <rect x={w*.06} y={h*.22} width={w*.88} height={h*.55} rx="18" fill="#3977B8"/>
      <rect x={w*.15} y={h*.30} width={w*.20} height={h*.22} fill="#D9F0F5"/>
      <rect x={w*.40} y={h*.30} width={w*.20} height={h*.22} fill="#D9F0F5"/>
      <rect x={w*.65} y={h*.30} width={w*.20} height={h*.22} fill="#D9F0F5"/>
      <circle cx={w*.25} cy={h*.78} r={h*.12} fill={INK}/>
      <circle cx={w*.75} cy={h*.78} r={h*.12} fill={INK}/>
    </g>;
  }
  if (action.type === "medicine") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <rect x={w*.25} y={h*.12} width={w*.50} height={h*.82} rx="14" fill="#FFFFFF"/>
      <rect x={w*.32} y="0" width={w*.36} height={h*.18} rx="7" fill="#F47762"/>
      <path d={`M${w*.5} ${h*.38} V${h*.70} M${w*.34} ${h*.54} H${w*.66}`} stroke="#F47762" strokeWidth="12"/>
    </g>;
  }
  if (action.type === "family") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      {[
        {x:.25,y:.27,r:.13,c:"#965F45"},
        {x:.72,y:.27,r:.13,c:"#B87958"},
        {x:.49,y:.48,r:.105,c:"#D49A70"},
      ].map((p,i)=><g key={i}>
        <circle cx={w*p.x} cy={h*p.y} r={Math.min(w,h)*p.r} fill={p.c}/>
        <path d={`M${w*(p.x-.16)} ${h*(p.y+.15)} Q${w*p.x} ${h*(p.y+.02)} ${w*(p.x+.16)} ${h*(p.y+.15)} L${w*(p.x+.21)} ${h*.94} H${w*(p.x-.21)}Z`} fill={i===1?"#F47762":i===2?"#FFD34E":"#3977B8"}/>
        <circle cx={w*(p.x-.045)} cy={h*(p.y-.015)} r={Math.min(w,h)*.012} fill={INK} stroke="none"/>
        <circle cx={w*(p.x+.045)} cy={h*(p.y-.015)} r={Math.min(w,h)*.012} fill={INK} stroke="none"/>
        <path d={`M${w*(p.x-.05)} ${h*(p.y+.045)} Q${w*p.x} ${h*(p.y+.105)} ${w*(p.x+.05)} ${h*(p.y+.045)}`} fill="none" stroke={INK} strokeWidth="4"/>
      </g>)}
    </g>;
  }
  if (action.type === "basket") {
    return <g transform={`translate(${tx} ${ty})`} {...outline}>
      <path d={`M${w*.08} ${h*.38} H${w*.92} L${w*.8} ${h*.95} H${w*.2}Z`} fill="#E7A45D"/>
      <circle cx={w*.30} cy={h*.39} r={h*.15} fill="#F47762" stroke={INK} strokeWidth="4"/>
      <circle cx={w*.52} cy={h*.34} r={h*.16} fill="#FFD34E" stroke={INK} strokeWidth="4"/>
      <path d={`M${w*.65} ${h*.43} Q${w*.78} ${h*.20} ${w*.86} ${h*.39} Q${w*.78} ${h*.58} ${w*.65} ${h*.43}Z`} fill="#28A7A0" stroke={INK} strokeWidth="4"/>
      <path d={`M${w*.25} ${h*.27} Q${w*.30} ${h*.18} ${w*.35} ${h*.28} M${w*.49} ${h*.18} Q${w*.54} ${h*.10} ${w*.58} ${h*.20}`} fill="none" stroke="#21776F" strokeWidth="5" strokeLinecap="round"/>
      <path d={`M${w*.25} ${h*.4} Q${w*.5} -${h*.22} ${w*.75} ${h*.4}`} fill="none" stroke={INK} strokeWidth="8"/>
      <path d={`M${w*.32} ${h*.48} V${h*.86} M${w*.5} ${h*.48} V${h*.86} M${w*.68} ${h*.48} V${h*.86}`} stroke="#A36B3F" strokeWidth="5"/>
    </g>;
  }
  return <g transform={`translate(${tx} ${ty})`} {...outline}>
    <rect width={w} height={h} rx="12" fill={accent}/>
  </g>;
};

const ActionLayer: React.FC<{ action: Action }> = ({ action }) => {
  const frame = useCurrentFrame();
  const start = action.start_frame ?? 0;
  const duration = action.draw_frames ?? 16;
  const reveal = interpolate(frame, [start, start + duration], [0, 1], clamp);
  const lifetime = action.end_frame === undefined ? 1 : interpolate(frame, [Math.max(start, action.end_frame - 4), action.end_frame], [1, 0], clamp);
  if (action.end_frame !== undefined && frame >= action.end_frame) return null;
  const pop = interpolate(
    frame,
    [start, start + duration * .42, start + duration * .72, start + duration],
    [.58, 1.13, .97, 1],
    { ...clamp, easing: Easing.out(Easing.back(1.35)) },
  );
  const impact = interpolate(frame, [start, start + 5, start + 13], [1, .22, 0], clamp);
  const ox = action.x ?? action.cx ?? action.x1 ?? 0;
  const oy = action.y ?? action.cy ?? action.y1 ?? 0;
  const idle = action.idle_animation;
  const idleFrame = idle ? Math.max(0, frame - idle.start_frame + (idle.phase_frames ?? 0)) : 0;
  const idleActive = Boolean(idle && frame >= idle.start_frame && frame <= idle.end_frame);
  const idlePhase = idleActive && idle ? (idleFrame / Math.max(1, idle.cycle_frames)) * Math.PI * 2 : 0;
  const idleOffset = idleActive ? Math.sin(idlePhase) * (idle?.amplitude ?? 3) : 0;
  const idleRotate = idleActive ? Math.sin(idlePhase) * 1.1 : 0;
  const centerX = ox + (action.width ?? 0) / 2;
  const centerY = oy + (action.height ?? 0) / 2;
  return action.type === "person" || action.type === "character"
    ? <Character action={action} frame={frame} progress={reveal * lifetime}/>
    : <g opacity={reveal * lifetime}
      transform={`translate(0 ${-idleOffset}) rotate(${idleRotate} ${centerX} ${centerY}) translate(${ox} ${oy}) scale(${pop}) translate(${-ox} ${-oy})`}
      style={{ filter: "drop-shadow(0 9px 8px rgba(38,55,70,.16))" }}>
        <Prop action={action} frame={frame}/>
        {frame >= start && frame <= start + 13 && action.type !== "text" && action.type !== "line" && action.type !== "arrow" &&
          <g transform={`translate(${centerX} ${centerY}) scale(${1 + impact * .18})`} fill="none" stroke={colorOf(action.color, YELLOW)} strokeWidth="5" strokeLinecap="round" opacity={impact}>
            <path d="M0 -34 V-52 M34 0 H52 M-34 0 H-52 M24 -24 L37 -37 M-24 -24 L-37 -37"/>
          </g>}
      </g>;
};

const RoomBackground: React.FC<{ width: number; height: number; environment?: string }> = ({ width, height, environment }) => {
  if (environment === "graphic") {
    return (
      <>
        <defs>
          <linearGradient id="graphic-backdrop" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stopColor="#FFF7E8"/>
            <stop offset="100%" stopColor="#D9F0F5"/>
          </linearGradient>
          <linearGradient id="graphic-panel" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stopColor="#FFFFFF"/>
            <stop offset="100%" stopColor="#D8D3F0"/>
          </linearGradient>
        </defs>
        <rect width={width} height={height} fill="url(#graphic-backdrop)"/>
        <circle cx={width*.84} cy={height*.16} r={width*.17} fill="#FFD34E" opacity=".38"/>
        <circle cx={width*.12} cy={height*.74} r={width*.22} fill="#F47762" opacity=".16"/>
        <path d={`M0 ${height*.84} Q${width*.5} ${height*.76} ${width} ${height*.84} V${height} H0Z`} fill="#BFE4F2"/>
        <g stroke={INK} strokeWidth="8" strokeLinejoin="round">
          <rect x={width*.12} y={height*.18} width={width*.76} height={height*.48} rx="34" fill="url(#graphic-panel)"/>
          <circle cx={width*.30} cy={height*.42} r={width*.085} fill="#FFD34E"/>
          <circle cx={width*.70} cy={height*.42} r={width*.085} fill="#F47762"/>
          <path d={`M${width*.40} ${height*.42} H${width*.58} M${width*.53} ${height*.36} L${width*.60} ${height*.42} L${width*.53} ${height*.48}`} fill="none" stroke={TEAL} strokeWidth="14" strokeLinecap="round"/>
        </g>
        <g fill={LAVENDER} opacity=".8">
          <circle cx={width*.09} cy={height*.20} r="13"/>
          <circle cx={width*.91} cy={height*.60} r="18"/>
          <circle cx={width*.18} cy={height*.58} r="9"/>
        </g>
      </>
    );
  }
  if (environment === "disclaimer") {
    return (
      <>
        <defs>
          <linearGradient id="disclaimer-backdrop" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#FFF7E8"/>
            <stop offset="100%" stopColor="#D9F0F5"/>
          </linearGradient>
        </defs>
        <rect width={width} height={height} fill="url(#disclaimer-backdrop)"/>
        <circle cx={width*.84} cy={height*.16} r={width*.14} fill="#D8D3F0" opacity=".7"/>
        <circle cx={width*.12} cy={height*.42} r={width*.10} fill="#F47762" opacity=".12"/>
        <path d={`M0 ${height*.90} Q${width*.5} ${height*.84} ${width} ${height*.90} V${height} H0Z`} fill="#BFE4F2"/>
        <rect x={width*.05} y={height*.50} width={width*.90} height={height*.35} rx="28"
          fill={WHITE} stroke={INK} strokeWidth="6"/>
      </>
    );
  }
  if (environment === "shop") {
    return (
      <>
        <rect width={width} height={height} fill="#FFF0D7"/>
        <path d={`M0 ${height*.72} H${width} V${height} H0Z`} fill="#E9C6A0"/>
        <path d={`M0 ${height*.18} H${width} V${height*.31} H0Z`} fill="#F47762" stroke={INK} strokeWidth="8"/>
        {Array.from({length: 8}, (_, i) => <path key={i} d={`M${i*width/8} ${height*.18} L${(i+1)*width/8} ${height*.31}`} stroke="#FFD34E" strokeWidth="16"/>)}
        <g stroke={INK} strokeWidth="8" strokeLinejoin="round">
          <rect x={width*.06} y={height*.37} width={width*.35} height={height*.25} rx="12" fill="#A7D8E8"/>
          <path d={`M${width*.06} ${height*.46} H${width*.41} M${width*.06} ${height*.54} H${width*.41}`} fill="none"/>
          {[0,1,2,3].map((n) => <g key={n}>
            <circle cx={width*(.12+n*.075)} cy={height*.43} r={width*.027} fill={["#F47762","#FFD34E","#28A7A0","#8E77C8"][n]}/>
            <circle cx={width*(.12+n*.075)} cy={height*.52} r={width*.027} fill={["#FFD34E","#28A7A0","#F47762","#8E77C8"][n]}/>
          </g>)}
          <rect x={width*.57} y={height*.37} width={width*.35} height={height*.25} rx="12" fill="#D6E8F1"/>
          <path d={`M${width*.57} ${height*.46} H${width*.92} M${width*.57} ${height*.54} H${width*.92}`} fill="none"/>
          <rect x={width*.12} y={height*.66} width={width*.76} height={height*.035} rx="12" fill="#A9784F"/>
        </g>
      </>
    );
  }
  if (environment === "bank") {
    return (
      <>
        <rect width={width} height={height} fill="#D9EEF5"/>
        <rect y={height*.73} width={width} height={height*.27} fill="#B8D2DF"/>
        <g stroke={INK} strokeWidth="9" strokeLinejoin="round">
          <path d={`M${width*.08} ${height*.28} L${width*.5} ${height*.08} L${width*.92} ${height*.28}Z`} fill="#FFD34E"/>
          <rect x={width*.11} y={height*.28} width={width*.78} height={height*.42} fill="#FFF9E9"/>
          {[.22,.41,.59,.78].map((v) => <g key={v}>
            <rect x={width*v-width*.045} y={height*.32} width={width*.09} height={height*.36} rx="12" fill="#82B8D1"/>
            <path d={`M${width*v} ${height*.35} V${height*.66}`} stroke="#FFFFFF" strokeWidth="5"/>
          </g>)}
          <rect x={width*.30} y={height*.53} width={width*.40} height={height*.17} rx="12" fill="#A9784F"/>
          <rect x={width*.34} y={height*.49} width={width*.32} height={height*.06} rx="8" fill="#E8C89B"/>
        </g>
        <circle cx={width*.5} cy={height*.20} r={width*.035} fill="#F47762" stroke={INK} strokeWidth="6"/>
      </>
    );
  }
  if (environment === "office") {
    return (
      <>
        <rect width={width} height={height} fill="#DCEFF5"/>
        <path d={`M0 ${height*.75} H${width} V${height} H0Z`} fill="#B8D0E0"/>
        <g stroke={INK} strokeWidth="8" strokeLinejoin="round">
          <rect x={width*.62} y={height*.10} width={width*.29} height={height*.30} rx="8" fill="#A7DCEC"/>
          <path d={`M${width*.765} ${height*.10} V${height*.40} M${width*.62} ${height*.25} H${width*.91}`} fill="none"/>
          <rect x={width*.12} y={height*.52} width={width*.55} height={height*.045} rx="10" fill="#A9784F"/>
          <path d={`M${width*.17} ${height*.565} V${height*.75} M${width*.62} ${height*.565} V${height*.75}`} fill="none"/>
          <rect x={width*.29} y={height*.30} width={width*.22} height={height*.19} rx="12" fill="#344A68"/>
          <rect x={width*.31} y={height*.32} width={width*.18} height={height*.14} rx="6" fill="#8ED6E6" strokeWidth="4"/>
          <path d={`M${width*.40} ${height*.49} V${height*.52} M${width*.35} ${height*.52} H${width*.45}`} fill="none"/>
          <path d={`M${width*.80} ${height*.68} Q${width*.74} ${height*.50} ${width*.80} ${height*.42} Q${width*.89} ${height*.50} ${width*.85} ${height*.68}Z`} fill={TEAL}/>
          <path d={`M${width*.82} ${height*.68} V${height*.78}`} fill="none"/>
        </g>
      </>
    );
  }
  if (environment === "home") {
    return (
      <>
        <rect width={width} height={height} fill="#F8E8D4"/>
        <path d={`M0 ${height*.74} H${width} V${height} H0Z`} fill="#D7BDA4"/>
        <g stroke={INK} strokeWidth="8" strokeLinejoin="round">
          <rect x={width*.10} y={height*.14} width={width*.28} height={height*.26} rx="12" fill="#A7DCEC"/>
          <path d={`M${width*.24} ${height*.14} V${height*.40} M${width*.10} ${height*.27} H${width*.38}`} fill="none"/>
          <rect x={width*.55} y={height*.49} width={width*.34} height={height*.17} rx="24" fill="#6D94CC"/>
          <rect x={width*.55} y={height*.39} width={width*.34} height={height*.13} rx="24" fill="#8EACD8"/>
          <path d={`M${width*.59} ${height*.66} V${height*.75} M${width*.85} ${height*.66} V${height*.75}`} fill="none"/>
          <rect x={width*.12} y={height*.56} width={width*.23} height={height*.035} rx="10" fill="#A9784F"/>
          <path d={`M${width*.16} ${height*.595} V${height*.73} M${width*.31} ${height*.595} V${height*.73}`} fill="none"/>
          <rect x={width*.42} y={height*.70} width={width*.46} height={height*.035} rx="10" fill="#A9784F"/>
          <path d={`M${width*.47} ${height*.735} V${height*.75} M${width*.83} ${height*.735} V${height*.75}`} fill="none"/>
        </g>
      </>
    );
  }
  if (environment === "street") {
    return (
      <>
        <rect width={width} height={height} fill="#BFE4F2"/>
        <circle cx={width*.82} cy={height*.14} r={width*.055} fill="#FFD34E"/>
        <path d={`M0 ${height*.68} H${width} V${height} H0Z`} fill="#6E8297"/>
        <g stroke={INK} strokeWidth="8" strokeLinejoin="round">
          <rect x={width*.07} y={height*.26} width={width*.30} height={height*.42} fill="#F6C98A"/>
          <path d={`M${width*.05} ${height*.27} L${width*.22} ${height*.12} L${width*.39} ${height*.27}Z`} fill="#F47762"/>
          <rect x={width*.13} y={height*.40} width={width*.18} height={height*.16} fill="#A7DCEC"/>
          <rect x={width*.60} y={height*.24} width={width*.29} height={height*.44} fill="#D9D2F0"/>
          <rect x={width*.68} y={height*.39} width={width*.13} height={height*.29} fill="#A7DCEC"/>
          <path d={`M${width*.48} ${height*.18} V${height*.68} M${width*.48} ${height*.18} Q${width*.58} ${height*.12} ${width*.60} ${height*.20}`} fill="none"/>
          <path d={`M${width*.05} ${height*.84} H${width*.95}`} stroke="#FFFFFF" strokeWidth="12" strokeDasharray="38 28"/>
        </g>
      </>
    );
  }
  return (
    <>
      <defs>
        <linearGradient id="cartoon-wall" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#D9F0F5"/><stop offset="100%" stopColor="#C4E4EF"/>
        </linearGradient>
        <linearGradient id="cartoon-floor" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#B7D5E5"/><stop offset="100%" stopColor="#8FB5CE"/>
        </linearGradient>
      </defs>
      <rect width={width} height={height} fill="url(#cartoon-wall)"/>
      <path d={`M0 ${height*.76} H${width} V${height} H0Z`} fill="url(#cartoon-floor)"/>
      <path d={`M0 ${height*.76} H${width}`} stroke="#6F9BB6" strokeWidth="8"/>
      {/* Furnished cartoon-room set dressing: original furniture, not copied from the references. */}
      <g stroke={INK} strokeWidth="7" strokeLinejoin="round">
        <g transform={`translate(${width*.025} ${height*.565})`}>
          <rect x="0" y="30" width={width*.285} height={height*.13} rx="34" fill="#4F78B7"/>
          <rect x="0" y="0" width={width*.285} height={height*.105} rx="30" fill="#6D94CC"/>
          <path d={`M20 ${height*.13} V${height*.18} M${width*.265} ${height*.13} V${height*.18}`} fill="none"/>
          <path d={`M${width*.095} 8 V${height*.10} M${width*.19} 8 V${height*.10}`} stroke="#DCEBFA" strokeWidth="5" fill="none"/>
        </g>
        <g transform={`translate(${width*.825} ${height*.34})`}>
          <rect x="0" y="0" width={width*.145} height={height*.34} rx="9" fill="#A9784F"/>
          <rect x="10" y="12" width={width*.125} height={height*.31} fill="#E8C89B" strokeWidth="4"/>
          {[.09,.17,.25].map((v, i) => <g key={i}>
            <path d={`M12 ${height*v} H${width*.135}`} stroke="#704A36" strokeWidth="6"/>
            {[0,1,2,3].map((n) => <rect key={n} x={18+n*width*.027} y={height*v-height*.055} width={width*.018} height={height*.05} rx="3" fill={["#E66C5D","#F0C34E","#4C91B9","#28A7A0"][(n+i)%4]} strokeWidth="3"/> )}
          </g>)}
        </g>
        <g transform={`translate(${width*.70} ${height*.48})`}>
          <path d={`M0 ${height*.13} V0 L${width*.065} -${height*.035} L${width*.13} 0 V${height*.13}`} fill="#F5C64E"/>
          <path d={`M${width*.065} ${height*.13} V${height*.25}`} fill="none" strokeWidth="9"/>
          <path d={`M${width*.025} ${height*.25} H${width*.105}`} fill="none" strokeWidth="9"/>
        </g>
        <g transform={`translate(${width*.36} ${height*.66})`}>
          <ellipse cx={width*.055} cy={height*.02} rx={width*.055} ry={height*.018} fill="#FFD34E"/>
          <path d={`M${width*.02} ${height*.02} L${width*.01} ${height*.085} M${width*.09} ${height*.02} L${width*.10} ${height*.085}`} fill="none"/>
        </g>
      </g>
      <g opacity=".32" fill={WHITE}>
        <circle cx={width*.12} cy={height*.12} r="10"/><circle cx={width*.88} cy={height*.2} r="8"/>
        <circle cx={width*.22} cy={height*.55} r="6"/><circle cx={width*.77} cy={height*.62} r="7"/>
      </g>
    </>
  );
};

const EmotionPop: React.FC<{ scene: SceneTrack }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const person = scene.actions.find((item) => item.type === "person" || item.type === "character");
  if (!person || person.visible === false) return null;
  const emotion = (person.expression ?? person.pose ?? "").toLowerCase();
  const cues: Record<string, { emoji: string; label: string }> = {
    worried: { emoji: "😟", label: "WORRIED" },
    overwhelmed: { emoji: "😵‍💫", label: "OVERWHELMED" },
    anxious: { emoji: "😰", label: "ANXIOUS" },
    concerned: { emoji: "😕", label: "CONCERNED" },
    thinking: { emoji: "🤔", label: "THINKING" },
    calm: { emoji: "😌", label: "CALM" },
    determined: { emoji: "💪", label: "DETERMINED" },
    relieved: { emoji: "😮‍💨", label: "RELIEVED" },
    celebrating: { emoji: "🎉", label: "CELEBRATING" },
    confident: { emoji: "😎", label: "CONFIDENT" },
    happy: { emoji: "😊", label: "HAPPY" },
  };
  const cue = cues[emotion] ?? cues[person.pose ?? ""] ?? null;
  if (!cue) return null;
  const start = Math.max(0, (person.start_frame ?? 0) + 7);
  const local = Math.max(0, frame - start);
  const entrance = interpolate(frame, [start, start + 8, start + 15], [0, 1.16, 1], clamp);
  const float = Math.sin(local / 8) * 5;
  const x = Math.min(scene.actions.length ? 1600 : 1600, Math.max(100, (person.x ?? 0) + (person.width ?? 250) * .68));
  const y = Math.max(75, (person.y ?? 0) - 20);
  return (
    <g opacity={interpolate(frame, [start, start + 5], [0, 1], clamp)}
      transform={`translate(${x} ${y + float}) scale(${entrance})`}>
      <ellipse cx="0" cy="0" rx="54" ry="48" fill="#FFFFFF" stroke={INK} strokeWidth="5"/>
      <path d="M-18 39 L-30 57 L4 43" fill="#FFFFFF" stroke={INK} strokeWidth="5" strokeLinejoin="round"/>
      <text x="0" y="16" textAnchor="middle" fontSize="48">{cue.emoji}</text>
      <text x="0" y="78" textAnchor="middle" fontSize="17" fontWeight="900" fill={INK}
        stroke="#FFFFFF" strokeWidth="4" paintOrder="stroke" letterSpacing="1">{cue.label}</text>
    </g>
  );
};

const SceneTrackView: React.FC<{ scene: SceneTrack; coordinateWidth: number; coordinateHeight: number }> = ({ scene, coordinateWidth, coordinateHeight }) => {
  const frame = useCurrentFrame();
  const fadeIn = interpolate(frame, [0, 5], [0, 1], clamp);
  const fadeOut = interpolate(frame, [scene.duration_frames-5, scene.duration_frames], [1, 0], clamp);
  const beats = scene.camera_beats?.length ? scene.camera_beats : [
    { frame: 0, focus_x: coordinateWidth / 2, focus_y: coordinateHeight / 2, zoom: 1 },
  ];
  const cameraFrames = beats.map((beat) => beat.frame);
  const cameraX = interpolate(frame, cameraFrames, beats.map((beat) => beat.focus_x), { ...clamp, easing: Easing.inOut(Easing.quad) });
  const cameraY = interpolate(frame, cameraFrames, beats.map((beat) => beat.focus_y), { ...clamp, easing: Easing.inOut(Easing.quad) });
  const authoredZoom = interpolate(frame, cameraFrames, beats.map((beat) => beat.zoom), { ...clamp, easing: Easing.inOut(Easing.quad) });
  // A restrained cinematic push-in gives every beat a little life between authored focus changes.
  const pushIn = 1 + Math.sin((frame / Math.max(1, scene.duration_frames)) * Math.PI) * .035;
  const cameraZoom = authoredZoom * pushIn;
  const viewWidth = coordinateWidth / cameraZoom;
  const viewHeight = coordinateHeight / cameraZoom;
  const viewX = Math.max(0, Math.min(coordinateWidth - viewWidth, cameraX - viewWidth / 2));
  const viewY = Math.max(0, Math.min(coordinateHeight - viewHeight, cameraY - viewHeight / 2));
  return (
    <AbsoluteFill style={{ opacity: Math.min(fadeIn, fadeOut) }}>
      <svg viewBox={`${viewX} ${viewY} ${viewWidth} ${viewHeight}`} preserveAspectRatio="xMidYMid meet"
        style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }}>
        <RoomBackground width={coordinateWidth} height={coordinateHeight} environment={scene.environment}/>
        {(scene.environment === "graphic"
          ? scene.actions.filter((action) => action.layer !== "environment")
          : scene.actions
        ).map((action, index) => <ActionLayer key={index} action={action}/>)}
      </svg>
    </AbsoluteFill>
  );
};

const Captions: React.FC<{ cues: CaptionCue[]; fps: number; suppressFromFrame?: number }> = ({ cues, fps, suppressFromFrame }) => {
  const frame = useCurrentFrame();
  const seconds = frame / fps;
  // The disclaimer card already carries the complete readable legal wording.
  // Suppress karaoke captions there so the same sentence is never duplicated.
  if (suppressFromFrame !== undefined && frame >= suppressFromFrame) return null;
  const activeIndex = cues.findIndex((item) => seconds >= item.start_seconds && seconds < item.end_seconds);
  if (activeIndex < 0) return null;
  const groupStart = Math.floor(activeIndex / 3) * 3;
  const visible = cues.slice(groupStart, groupStart + 3);
  return (
    <div style={{
      position: "absolute", left: "6%", right: "6%", bottom: "9%",
      maxWidth: "88%", margin: "0 auto",
      display: "flex", justifyContent: "center", alignItems: "center",
      flexWrap: "wrap", columnGap: 22, rowGap: 8, padding: "13px 22px",
      background: "rgba(38,55,70,.94)", border: "3px solid #FFFFFF",
      borderRadius: 20, boxShadow: "0 5px 0 rgba(0,0,0,.18)",
      fontFamily: "Arial Black, Arial, sans-serif", fontSize: 56,
      lineHeight: 1.12, fontWeight: 900, textAlign: "center",
      letterSpacing: ".3px",
    }}>
      {visible.map((word, offset) => {
        const index = groupStart + offset;
        const active = index === activeIndex;
        return <span key={index} style={{
          color: active ? YELLOW : WHITE,
          WebkitTextStroke: "2px #243746",
          paintOrder: "stroke",
          textShadow: "3px 4px 0 #243746, 0 0 8px rgba(0,0,0,.18)",
          transform: active ? "scale(1.08)" : "scale(1)",
          display: "inline-block",
        }}>{word.text}</span>;
      })}
    </div>
  );
};

const SceneWipe: React.FC<{ duration: number; color: string }> = ({ duration, color }) => {
  const frame = useCurrentFrame();
  const progress = interpolate(frame, [0, Math.max(1, duration)], [0, 1], clamp);
  const x = 115 - progress * 230;
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "transparent" }}>
      <div style={{
        position: "absolute", top: "-8%", bottom: "-8%", left: 0, width: "140%",
        background: color, transform: `translateX(${x}%) skewX(-12deg)`,
        borderLeft: "16px solid #263746", borderRight: "16px solid #263746",
      }}/>
    </AbsoluteFill>
  );
};

export const NarratedProduction: React.FC<Props> = ({ manifest, audioSrc }) => (
  <AbsoluteFill style={{ background: "#D9F0F5" }}>
    {manifest.scenes.map((scene, index) => {
      const next = manifest.scenes[index + 1];
      const gap = next
        ? Math.max(0, next.start_frame - (scene.start_frame + scene.duration_frames))
        : 0;
      const wipeColors = [CORAL, TEAL, YELLOW, BLUE];
      return (
        <React.Fragment key={scene.id}>
          <Sequence from={scene.start_frame} durationInFrames={scene.duration_frames}>
            <SceneTrackView scene={scene} coordinateWidth={manifest.coordinate_width} coordinateHeight={manifest.coordinate_height}/>
          </Sequence>
          {gap > 0 && (
            <Sequence from={scene.start_frame + scene.duration_frames} durationInFrames={gap}>
              <SceneWipe duration={gap} color={wipeColors[index % wipeColors.length]}/>
            </Sequence>
          )}
        </React.Fragment>
      );
    })}
    <Audio src={staticFile(audioSrc)} />
    <Captions
      cues={manifest.captions}
      fps={manifest.fps}
      suppressFromFrame={manifest.scenes.find((scene) => scene.environment === "disclaimer")?.start_frame}
    />
  </AbsoluteFill>
);
